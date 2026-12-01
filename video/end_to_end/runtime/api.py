import json, os, time
from pathlib import Path
import urllib.request,urllib.error
from .common import canonical,check_stop,digest_text,dump,freeze,read,scorer_model

class API:
    def __init__(self,run):
        self.run=Path(run)
        self.endpoint=os.environ.get('EVAL_API_BASE_URL','').rstrip('/')
        if self.endpoint and not self.endpoint.startswith('https://'):
            raise ValueError('EVAL_API_BASE_URL must use HTTPS')

    @staticmethod
    def parse(raw,kind):
        response=None
        if kind=='scorer':
            for line in raw.splitlines():
                if not line.startswith('data:'):continue
                try:e=json.loads(line[5:].strip())
                except ValueError:continue
                if e.get('type') in ('response.completed','response.incomplete','response.failed'):response=e.get('response',{})
                elif e.get('type')=='error':response={'status':'error','error':e}
        if response is None:
            try:response=json.loads(raw)
            except ValueError:response={'status':'error','error':'No terminal response'}
        return response

    @staticmethod
    def completed(response,kind):
        if kind=='scorer':return response.get('status')=='completed'
        return bool(response.get('choices')) and str(response['choices'][0].get('finish_reason')).lower()=='stop'

    @staticmethod
    def answer(response,kind):
        if kind=='scorer':
            if response.get('model')!=scorer_model():raise RuntimeError('Unexpected scorer model')
            txt=''.join(x.get('text','') for m in response.get('output',[]) if m.get('type')=='message' for x in m.get('content',[]) if x.get('type')=='output_text')
        else:txt=response['choices'][0]['message']['content']
        clean=txt.strip()
        if clean.startswith('```'):clean=clean.split('\n',1)[1].rsplit('```',1)[0].strip()
        return txt,json.loads(clean)

    def call(self,folder,signature,body,kind):
        if not self.endpoint:
            raise ValueError('Set EVAL_API_BASE_URL before model calls')
        folder=Path(folder);folder.mkdir(parents=True,exist_ok=True)
        freeze(folder/'request_signature.json',{**signature,'endpoint':self.endpoint})
        for attempt in (1,2):
            rp=folder/f'response_{attempt}.json'
            if rp.exists():response=read(rp)
            else:
                check_stop(self.run)
                # A raw complete reply is recovered locally without issuing another request.
                rawp=folder/f'response_{attempt}.raw'
                inflight=folder/f'inflight_{attempt}.json'
                if rawp.exists():
                    response=self.parse(rawp.read_text(encoding='utf-8'),kind)
                    if not self.completed(response,kind):raise RuntimeError('Interrupted request has uncertain outcome; inspect raw response before explicit retry')
                    response['_run']={'recovered_from_raw':True,'attempt':attempt}
                elif inflight.exists():raise RuntimeError('Previous request outcome unknown; inspect inflight marker before explicit retry')
                else:
                    key=os.environ.get('EVAL_API_TOKEN')
                    if not key:raise RuntimeError('Set EVAL_API_TOKEN')
                    if '\n' in key:raise RuntimeError('Invalid API credential')
                    dump(inflight,{'started_at':time.time(),'kind':kind,'model':body['model'],'request_sha256':digest_text(canonical(signature))})
                    started=time.monotonic();raw='';http=None;transport_error=None
                    try:
                        request=urllib.request.Request(self.endpoint+('/responses' if kind=='scorer' else '/chat/completions'),data=json.dumps(body,ensure_ascii=False).encode(),headers={'Authorization':'Bearer '+key,'Content-Type':'application/json'},method='POST')
                        with urllib.request.urlopen(request,timeout=900) as r:
                            http=r.status
                            # Each chunk is saved so an interrupted complete reply can be recovered.
                            with rawp.open('wb') as f:
                                for chunk in iter(lambda:r.read(65536),b''):
                                    if chunk:f.write(chunk.replace(key.encode(),b'[REDACTED]'))
                            raw=rawp.read_text(encoding='utf-8',errors='replace')
                    except urllib.error.HTTPError as e:
                        http=e.code;raw=e.read().decode('utf-8',errors='replace').replace(key,'[REDACTED]');rawp.write_text(raw,encoding='utf-8')
                    except (urllib.error.URLError,TimeoutError,OSError) as e:transport_error=str(e).replace(key,'[REDACTED]')
                    response=self.parse(raw,kind)
                    response['_run']={'elapsed_s':round(time.monotonic()-started,2),'http':http,'attempt':attempt,'transport_error':transport_error,'max_output_tokens':body.get('max_output_tokens',body.get('max_tokens'))}
                    if transport_error:response.setdefault('error',transport_error)
                dump(rp,response)
                if inflight.exists():inflight.unlink()  # Only our temporary marker, never source data.
            if self.completed(response,kind):
                txt,ans=self.answer(response,kind);(folder/'answer.txt').write_text(txt,encoding='utf-8');return ans
            msg=json.dumps(response.get('error') or response.get('incomplete_details') or response.get('choices',[]),ensure_ascii=False).lower()
            if attempt==1 and ('max_output_tokens' in msg or '"finish_reason": "length"' in msg):
                if kind=='scorer':body['max_output_tokens']=24000
                else:body['max_tokens']=16000
                continue
            if attempt==1 and any(s in msg for s in ('no terminal response','service_unavailable','overloaded','rate_limit','429','502','503','504','connection reset','timed out')):
                time.sleep(2);continue
            raise RuntimeError(f'{folder.name}: model response failed ({msg[:400]})')
        raise RuntimeError('Technical retry exhausted')
