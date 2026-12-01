"""Streaming judge client and timestamped 4x4 contact sheets."""
import asyncio
import base64
import json
import os
import random
import re
import time
import traceback
from pathlib import Path
from judge_transport import event_status, retry_delay

import httpx
from contact_sheet import CONTACT_SHEET, compose_contact_sheet, contact_sheet_grid

BASE_URL = os.environ.get('JUDGE_BASE_URL', '').rstrip('/')
BUCKETS = os.environ.get('JUDGE_BUCKETS', '')
RETRY_BUCKETS = os.environ.get('JUDGE_RETRY_BUCKETS',
    'gpt-6.1-sol:responses:xhigh:128000,azure.gpt-6-astra:responses:xhigh:128000,'
    'gemini-4-argon:chat:xhigh:128000,claude-opus-5-5:chat:xhigh:128000')
INFLIGHT, RPM = int(os.environ.get('JUDGE_INFLIGHT', '1000')), int(os.environ.get('JUDGE_RPM', '500'))
REQUEST_TIMEOUT, CALL_BUDGET, NETWORK_ATTEMPTS = 600, 3600, 3
PROGRESS_INTERVAL = float(os.environ.get('JUDGE_PROGRESS_INTERVAL', '60'))

REFUSAL = "I'm sorry, but I cannot assist with that request"

def read_json(p, default=None):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return default


def write_json(p, obj):
    p = Path(p); p.parent.mkdir(parents=True, exist_ok=True)
    t = p.with_name(p.name + '.tmp'); t.write_text(json.dumps(obj, ensure_ascii=False, indent=1)); t.replace(p)


def parse_json(text):
    t = text.strip()
    m = re.search(r'```(?:json)?\s*\n([\s\S]*?)```', t)
    if m:
        t = m.group(1).strip()
    return json.JSONDecoder().raw_decode(t[t.find('{'):])[0]


class APIError(RuntimeError):
    def __init__(self, message, category='api_error', action='next_bucket', retryable=True):
        super().__init__(message)
        self.category, self.action, self.retryable = category, action, retryable


class StreamCut(RuntimeError):
    pass


def append_event(path, event):
    path = Path(path); path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a', encoding='utf-8') as file:
        file.write(json.dumps(event, ensure_ascii=False) + '\n')


def scrub(text, secrets=()):
    for secret in secrets:
        if secret:
            text = text.replace(secret, '[REDACTED]')
    return re.sub(r'data:image/[^;,\s]+;base64,[A-Za-z0-9+/=]+', '[IMAGE_DATA]', text)


def image_data_url(path):
    """Embed the original local image bytes without resizing or reencoding."""
    data = Path(path).read_bytes()
    if data.startswith(b'\x89PNG\r\n\x1a\n'):
        mime = 'image/png'
    elif data.startswith(b'\xff\xd8\xff'):
        mime = 'image/jpeg'
    elif data.startswith((b'GIF87a', b'GIF89a')):
        mime = 'image/gif'
    elif data.startswith(b'RIFF') and data[8:12] == b'WEBP':
        mime = 'image/webp'
    else:
        raise ValueError(f'Unsupported image format: {path}')
    return f'data:{mime};base64,' + base64.b64encode(data).decode('ascii')


def classify_http(status, text):
    if status == 429:
        return 'rate_limit', 'retry', True
    lower = text.lower()
    if REFUSAL.lower() in lower or any(word in lower for word in
                                      ('content_filter', 'content policy', 'content_policy',
                                       'content filtering', 'safety policy')):
        return 'content_filter', 'next_bucket', False
    if status == 429:
        return 'rate_limit', 'retry', True
    if status in (401, 403) or any(word in lower for word in
                                 ('invalid_api_key', 'authentication_error', 'permission_denied')):
        return 'authentication_error', 'stop_check_credentials', False
    if status == 413 or any(word in lower for word in
                           ('context_length_exceeded', 'request_too_large', 'payload_too_large')):
        return 'request_too_large', 'stop_reduce_request_size', False
    if status == 404 or ('model' in lower and any(word in lower for word in
                        ('not found', 'does not exist', 'unsupported', 'not available'))):
        return 'model_unavailable', 'next_bucket', False
    if any(word in lower for word in ('invalid_request_error', 'invalid_parameter', 'unsupported_parameter')):
        return 'invalid_request', 'stop_check_request', False
    if status in (408, 504):
        return 'upstream_timeout', 'retry', True
    if status in (500, 502, 503):
        return 'server_error', 'retry', True
    return 'invalid_request', 'stop_check_request', False


def note_bytes(progress, chunk):
    if progress is not None and chunk:
        progress['received_bytes'] += len(chunk)
        progress['last_data_monotonic'] = time.monotonic()
        progress['last_data_at'] = time.strftime('%F %T')


def note_response(progress, response):
    if progress is not None:
        progress.update(phase='streaming' if response.is_success else 'http_error',
                        http_status=response.status_code)
        progress['_response_headers'] = {
            key: value for key, value in response.headers.items()
            if any(name in key for name in ('request-id', 'requestid', 'trace', 'correlation'))
            or key in ('content-type', 'retry-after', 'date')}


async def error_body(response, progress):
    chunks = []
    if progress is not None:
        progress['_error_body_chunks'] = chunks
    async for chunk in response.aiter_bytes():
        chunks.append(chunk)
        note_bytes(progress, chunk)
    return b''.join(chunks).decode('utf-8', errors='replace')


def request_context(messages):
    for message in messages:
        content = message.get('content')
        if message.get('role') == 'user' and isinstance(content, list) and content:
            try:
                payload = json.loads(content[0]['text'])
            except (KeyError, ValueError):
                continue
            return {key: payload[key] for key in ('execution_request_id', 'request_group_id',
                    'case_key', 'model_id', 'video_key') if key in payload}
    return {}


async def _sse_lines(response, progress=None):
    """SSE lines split on raw b'\\n' and decoded as UTF-8 (aiter_lines() also breaks at U+2028 / U+0085 inside JSON strings)"""
    buf = b''
    async for chunk in response.aiter_bytes():
        note_bytes(progress, chunk)
        buf += chunk
        *lines, buf = buf.split(b'\n')
        for raw in lines:
            yield raw.decode('utf-8', 'replace').rstrip('\r')
    if buf:
        yield buf.decode('utf-8', 'replace').rstrip('\r')


def to_responses(body):
    """chat-completions body -> Responses body (same model, effort and output budget)"""
    instructions, inp = None, []
    for m in body['messages']:
        if m['role'] == 'system' and instructions is None and isinstance(m['content'], str):
            instructions = m['content']; continue
        c = m['content']; parts = []
        if isinstance(c, str):
            parts = [{'type': 'input_text', 'text': c}]
        else:
            for x in c:
                if x.get('type') == 'text':
                    parts.append({'type': 'input_text', 'text': x['text']})
                elif x.get('type') == 'image_url':
                    iu = x['image_url']; url = iu['url'] if isinstance(iu, dict) else iu
                    parts.append({'type': 'input_image', 'image_url': url, **({'detail': iu['detail']} if isinstance(iu, dict) and iu.get('detail') else {})})
        inp.append({'role': 'developer' if m['role'] == 'system' else m['role'], 'content': parts})
    rb = {'model': body['model'], 'input': inp, 'stream': True, 'store': False, 'max_output_tokens': body['max_completion_tokens']}
    if instructions is not None:
        rb['instructions'] = instructions
    if 'reasoning_effort' in body:
        rb['reasoning'] = {'effort': body['reasoning_effort']}
    return rb


async def _stream_responses(http, url, headers, rbody, timeout, progress=None):
    async with http.stream('POST', url, headers=headers, json=rbody, timeout=timeout) as response:
        note_response(progress, response)
        if not response.is_success:
            return response.status_code, await error_body(response, progress), None
        parts, status, usage, why = [], None, {}, None
        if progress is not None:
            progress['_output_parts'] = parts
        async for line in _sse_lines(response, progress):
            if not line.startswith('data:'):
                continue
            payload = line[5:].strip()
            if payload == '[DONE]':
                break
            try:
                ev = json.loads(payload)
            except ValueError:
                continue
            t = ev.get('type', '')
            if progress is not None:
                progress['last_event'] = t
                if (ev.get('response') or {}).get('id'):
                    progress['_response_id'] = ev['response']['id']
            if t == 'response.output_text.delta':
                parts.append(ev.get('delta', ''))
                if progress is not None:
                    progress['text_characters'] += len(ev.get('delta', ''))
            elif t in ('response.completed', 'response.incomplete'):
                r = ev.get('response') or {}; status = r.get('status'); usage = r.get('usage') or {}; why = (r.get('incomplete_details') or {}).get('reason')
                if not parts:
                    parts = [c.get('text', '') for it in r.get('output', []) if it.get('type') == 'message' for c in it.get('content', []) if c.get('type') in ('output_text', 'text')]
                    if progress is not None:
                        progress['text_characters'] = sum(len(part) for part in parts)
                        progress['_output_parts'] = parts
            elif t in ('response.failed', 'error'):
                failed = ev.get('response') or {}
                error = ev.get('error') or failed.get('error')
                details = error or {'type': t, 'response_id': failed.get('id'),
                                   'status': failed.get('status'), 'error': None}
                if progress is not None:
                    progress['_error_event'] = ev
                    progress['_error_payload'] = payload
                txt = json.dumps(details, ensure_ascii=False)
                return event_status(ev), txt, None
        if status is None:
            raise StreamCut('responses stream ended without a completion event')
        return response.status_code, ''.join(parts), {'usage': usage, 'finish': 'stop' if status == 'completed' else str(why or status)}


async def _stream_chat(http, url, headers, body, timeout, progress=None):
    async with http.stream('POST', url, headers=headers, json={**body, 'stream': True, 'stream_options': {'include_usage': True}}, timeout=timeout) as response:
        note_response(progress, response)
        if not response.is_success:
            return response.status_code, await error_body(response, progress), None
        parts, finish, usage = [], None, {}
        if progress is not None:
            progress['_output_parts'] = parts
        async for line in _sse_lines(response, progress):
            if not line.startswith('data:'):
                continue
            payload = line[5:].strip()
            if payload == '[DONE]':
                break
            try:
                ev = json.loads(payload)
            except ValueError:
                continue
            if progress is not None and ev.get('id'):
                progress['_response_id'] = ev['id']
            if ev.get('error'):
                if progress is not None:
                    progress['last_event'] = 'error'
                    progress['_error_event'] = ev
                    progress['_error_payload'] = payload
                txt = json.dumps(ev, ensure_ascii=False)
                return event_status(ev), txt, None
            if ev.get('usage'):
                usage = ev['usage']
            if progress is not None:
                progress['last_event'] = 'chat.completion.chunk'
            for ch in ev.get('choices') or []:
                delta = ch.get('delta') or {}
                if delta.get('content'):
                    parts.append(delta['content'])
                    if progress is not None:
                        progress['text_characters'] += len(delta['content'])
                if ch.get('finish_reason'):
                    finish = ch['finish_reason']
        if finish is None:   # never accept a partial output
            raise StreamCut('stream ended without finish_reason')
        return response.status_code, ''.join(parts), {'usage': usage, 'finish': finish}


class Bucket:
    def __init__(self, spec):
        x = spec.split(':')
        self.model = x[0]; self.protocol = x[1] if len(x) > 1 and x[1] else 'responses'
        self.effort = x[2] if len(x) > 2 and x[2] else 'xhigh'; self.max_out = int(x[3]) if len(x) > 3 and x[3] else 128000
        self.sem = asyncio.Semaphore(INFLIGHT); self.interval = 60.0 / RPM; self.next = 0.0; self.lock = asyncio.Lock(); self.busy = 0

    async def slot(self):   # requests per minute
        async with self.lock:
            now = time.monotonic(); wait = max(0.0, self.next - now); self.next = max(now, self.next) + self.interval
        if wait:
            await asyncio.sleep(wait)


class Judge:
    """judge buckets; each call to the least busy bucket, the next one on an API error or a content-filter refusal"""
    def __init__(self, buckets=BUCKETS, error_log=None):
        self.key = os.environ.get('JUDGE_API_KEY') or ''
        if not self.key:
            raise SystemExit('set JUDGE_API_KEY')
        if not BASE_URL:
            raise SystemExit('set JUDGE_BASE_URL or pass --base-url')
        if not buckets.strip():
            raise SystemExit('set JUDGE_BUCKETS or pass --buckets')
        self.buckets = [Bucket(s) for s in buckets.split(',') if s.strip()]
        self.error_log = Path(error_log) if error_log is not None else None
        n = INFLIGHT * len(self.buckets)
        self.http = httpx.AsyncClient(limits=httpx.Limits(max_connections=n, max_keepalive_connections=n), follow_redirects=False, trust_env=False)

    async def close(self):
        await self.http.aclose()

    def scrub(self, text):
        return scrub(text, (self.key,))

    async def prepare_images(self, messages):
        paths = {part['image_url']['url'] if isinstance(part['image_url'], dict) else part['image_url'] for message in messages
                 if isinstance(message.get('content'), list) for part in message['content']
                 if part.get('type') == 'image_url'}
        paths = sorted(paths)
        urls = await asyncio.gather(*(asyncio.to_thread(image_data_url, path) for path in paths))
        return dict(zip(paths, urls))

    def image_messages(self, messages, images):
        result = []
        for message in messages:
            content = message.get('content')
            if isinstance(content, list):
                content = [({**part, 'image_url': {**part['image_url'], 'url': images[part['image_url']['url']]}}
                            if isinstance(part['image_url'], dict) else {**part, 'image_url': images[part['image_url']]})
                           if part.get('type') == 'image_url' else part for part in content]
            result.append({**message, 'content': content})
        return result

    def log_error(self, bucket, record, context, category, error, next_action,
                  progress=None, exception=None, delay=0, classification_status=None):
        progress = progress or {}
        response_headers = progress.get('_response_headers', {})
        event = {'time': time.strftime('%F %T'), **context,
                 'model': bucket.model, 'protocol': bucket.protocol,
                 'endpoint': BASE_URL + ('/responses' if bucket.protocol == 'responses' else '/chat/completions'),
                 'call_record': str(Path(record).resolve()), 'attempt': progress.get('attempt'),
                 'category': category, 'error': error, 'next_action': next_action,
                 'retry_delay_seconds': delay, 'phase': progress.get('phase'),
                 'http_status': progress.get('http_status'),
                 'classification_status': classification_status,
                 'response_headers': response_headers,
                 'server_request_ids': {key: value for key, value in response_headers.items()
                                        if key not in ('content-type', 'retry-after', 'date')},
                 'response_id': progress.get('_response_id'),
                 'response_body': (progress.get('_error_payload') or
                                   b''.join(progress.get('_error_body_chunks', [])).decode('utf-8', errors='replace') or None),
                 'response_error_event': progress.get('_error_event'),
                 'received_output_text': ''.join(progress.get('_output_parts', [])),
                 'received_bytes': progress.get('received_bytes', 0),
                 'exception_type': type(exception).__name__ if exception is not None else None,
                 'exception_repr': repr(exception) if exception is not None else None,
                 'traceback': ''.join(traceback.format_exception(exception)) if exception is not None else None}
        try:
            response_json = json.loads(event['response_body']) if event['response_body'] else None
        except ValueError:
            response_json = None
        event['response_json'] = response_json
        pending = [('', response_json)]
        while pending:
            prefix, node = pending.pop()
            if not isinstance(node, dict):
                continue
            for name in ('request_id', 'trace_id', 'requestId', 'traceId'):
                if node.get(name) is not None:
                    event['server_request_ids'][prefix + name] = node[name]
            for name in ('error', 'response'):
                if isinstance(node.get(name), dict):
                    pending.append((prefix + name + '.', node[name]))
        event = json.loads(self.scrub(json.dumps(event, ensure_ascii=False)))
        path = self.error_log or Path(record).parent.parent / 'request_errors_full.jsonl'
        append_event(path, event)

    async def generate(self, messages, record):
        err = None
        context = request_context(messages)
        try:
            images = await self.prepare_images(messages)
        except Exception as error:
            self.log_error(self.buckets[0], record, context, 'media_read_error', str(error),
                           'stop_check_media', exception=error)
            raise APIError(self.scrub(str(error)), 'media_read_error', 'stop_check_media', False) from error
        for b in sorted(self.buckets, key=lambda b: b.busy):
            record = Path(record)
            bucket_record = record.with_name(f'{record.stem}.{b.model}.json')
            b.busy += 1
            try:
                text = await asyncio.wait_for(self._call(b, messages, bucket_record, images), CALL_BUDGET)
                if REFUSAL in text[-400:]:   # the gateway's content filter cut the answer
                    err = APIError(f'content filter refusal on {b.model}', 'content_filter', 'next_bucket', False)
                    saved = read_json(bucket_record, {})
                    saved.update(status='failed', error=str(err), category=err.category, next_action=err.action)
                    saved['progress']['phase'] = 'refused'
                    write_json(bucket_record, saved)
                    append_event(bucket_record.with_suffix('.progress.jsonl'),
                                 {'event': 'error', 'model': b.model, 'error': str(err),
                                  'category': err.category, 'next_action': err.action})
                    self.log_error(b, bucket_record, context, err.category, str(err), err.action,
                                   {**saved.get('progress', {}), '_response_headers': saved.get('response_headers', {}),
                                    '_response_id': saved.get('response_id'), '_output_parts': [text]})
                    print(f'[error] {bucket_record}: content_filter; next_bucket', flush=True)
                    continue
                return text
            except asyncio.TimeoutError as timeout:
                err = APIError(f'Bucket call exceeded {CALL_BUDGET}s on {b.model}', 'call_timeout')
                saved = read_json(bucket_record, {})
                saved.update(status='timeout', error=str(err), category=err.category, next_action=err.action)
                write_json(bucket_record, saved)
                append_event(bucket_record.with_suffix('.progress.jsonl'),
                             {'event': 'error', 'model': b.model, 'category': err.category,
                              'error': str(err), 'next_action': err.action})
                self.log_error(b, bucket_record, context, err.category, str(err), err.action,
                               {**saved.get('progress', {}), '_response_headers': saved.get('response_headers', {}),
                                '_response_id': saved.get('response_id')}, exception=timeout)
                print(f'[error] {bucket_record}: call_timeout; next_bucket', flush=True)
            except APIError as e:
                if e.action.startswith('stop'):
                    raise
                err = e
            finally:
                b.busy -= 1
        raise err

    async def _call(self, b, messages, record, images):
        body = {'model': b.model, 'messages': messages, 'stream': False, 'max_completion_tokens': b.max_out, 'reasoning_effort': b.effort}
        headers = {'Authorization': 'Bearer ' + self.key, 'Content-Type': 'application/json'}
        rec = {'model': b.model, 'protocol': b.protocol, 'effort': b.effort,
               'started': time.strftime('%F %T'), 'status': 'running', 'attempts': []}
        t0 = time.monotonic()
        context = request_context(messages)
        progress = {'phase': 'waiting_bucket', 'attempt': 0, 'received_bytes': 0,
                    'text_characters': 0, 'last_event': None, 'last_data_at': None,
                    'last_data_monotonic': None}

        def emit(event):
            now = time.monotonic()
            public = {k: v for k, v in progress.items()
                      if k != 'last_data_monotonic' and not k.startswith('_')}
            public['last_data_seconds_ago'] = (round(now - progress['last_data_monotonic'], 1)
                                               if progress['last_data_monotonic'] is not None else None)
            rec.update(seconds=round(now - t0, 1), progress=public)
            rec.update(response_headers=progress.get('_response_headers', {}),
                       response_id=progress.get('_response_id'))
            write_json(record, rec)
            entry = {'event': event, 'time': time.strftime('%F %T'), 'model': b.model,
                     'status': rec['status'], 'elapsed_seconds': rec['seconds'], **public}
            for key in ('error', 'category', 'next_action', 'retry_delay_seconds'):
                if key in rec:
                    entry[key] = rec[key]
            append_event(record.with_suffix('.progress.jsonl'), entry)

        async def watch():
            while True:
                await asyncio.sleep(PROGRESS_INTERVAL)
                emit('progress')
                print(f'[progress] {record}: {progress["phase"]}, {rec["seconds"]}s, '
                      f'attempt {progress["attempt"]}, {progress["received_bytes"]} bytes, '
                      f'{progress["text_characters"]} text chars', flush=True)

        emit('started')
        monitor = asyncio.create_task(watch())
        try:
            async with b.sem:
                for attempt in range(NETWORK_ATTEMPTS):
                    for field in list(progress):
                        if field.startswith('_'):
                            progress.pop(field)
                    progress.update(phase='waiting_rate_limit', attempt=attempt + 1, received_bytes=0,
                                    text_characters=0, last_data_monotonic=None, last_data_at=None,
                                    last_event=None, http_status=None)
                    await b.slot(); t = time.monotonic()
                    progress['phase'] = 'awaiting_response'
                    for field in ('error', 'category', 'next_action', 'retry_delay_seconds'):
                        rec.pop(field, None)
                    rec['status'] = 'running'; emit('attempt_started')
                    exception = None
                    try:
                        body['messages'] = self.image_messages(messages, images)
                        tm = httpx.Timeout(3600, connect=15, read=REQUEST_TIMEOUT)
                        if b.protocol == 'responses':
                            status, text, info = await _stream_responses(
                                self.http, BASE_URL + '/responses', headers, to_responses(body), tm, progress)
                        else:
                            status, text, info = await _stream_chat(
                                self.http, BASE_URL + '/chat/completions', headers, body, tm, progress)
                    except (StreamCut, httpx.TransportError) as error:
                        exception = error
                        category = ('stream_interrupted' if isinstance(error, StreamCut) else
                                    'network_timeout' if isinstance(error, httpx.TimeoutException) else 'network_error')
                        message = self.scrub(f'{type(error).__name__}: {error}')[:2000]
                        status = None
                    else:
                        rec['attempts'].append({'status': status, 'seconds': round(time.monotonic() - t, 1)})
                        if 200 <= status < 300:
                            rec.update(status='success', text=self.scrub(text), **info)
                            progress['phase'] = 'completed'; emit('completed')
                            return text
                        message = self.scrub(text)[:2000]
                        category, action, retryable = classify_http(status, text)
                    if status is None:
                        action, retryable = 'retry', True
                        rec['attempts'].append({'seconds': round(time.monotonic() - t, 1)})
                    rec['attempts'][-1].update(error=message, category=category)
                    can_retry = retryable and attempt + 1 < NETWORK_ATTEMPTS
                    next_action = 'retry' if can_retry else (action if action.startswith('stop') else 'next_bucket')
                    rec.update(status='retrying' if can_retry else 'failed', error=message,
                               category=category, next_action=next_action)
                    progress['phase'] = 'backoff' if can_retry else 'failed'
                    delay = (30 if status == 429 else min(30, 2 ** attempt) + random.uniform(0, 1)) if can_retry else 0
                    if can_retry and status == 429:
                        delay = max(delay, retry_delay(attempt, status, progress.get('_response_headers', {}).get('retry-after')))
                    rec['retry_delay_seconds'] = delay
                    self.log_error(b, record, context, category, message, next_action,
                                   progress, exception, delay, status)
                    emit('error')
                    print(f'[error] {record}: {category}; {message[:300]}; '
                          f'{next_action}, delay={delay:.1f}s', flush=True)
                    if not can_retry:
                        raise APIError(message, category, next_action, retryable)
                    await asyncio.sleep(delay)
        except asyncio.CancelledError as error:
            self.log_error(b, record, context, 'cancelled', 'Call cancelled', 'stop',
                           progress, exception=error)
            rec['status'] = 'cancelled'; progress['phase'] = 'cancelled'; emit('cancelled')
            raise
        except APIError:
            raise
        except Exception as error:
            self.log_error(b, record, context, 'internal_error', str(error), 'stop_check_error',
                           progress, exception=error)
            rec.update(status='failed', category='internal_error', next_action='stop_check_error',
                       error=self.scrub(f'{type(error).__name__}: {error}'))
            progress['phase'] = 'failed'; emit('error')
            raise
        finally:
            monitor.cancel()
            try:
                await monitor
            except asyncio.CancelledError:
                pass


def image_part(path):
    """Keep a local path in evidence records; inline its bytes when sending a request."""
    return {'type': 'image_url', 'image_url': {'url': str(Path(path).resolve()), 'detail': 'high'}}


