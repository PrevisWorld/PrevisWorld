"""Status-based transport helpers; do not inspect response prose for retries."""
import email.utils
import time


def event_status(event):
    response = event.get('response') or {}
    error = response.get('error') or event.get('error') or {}
    if not isinstance(error, dict):
        return 500
    for record in (error, response, event):
        for key in ('status_code', 'http_status', 'http_status_code'):
            value = record.get(key)
            if isinstance(value, int) and 400 <= value <= 599:
                return value
    # Exact structured error identifiers, never a substring or regex search
    # through the response body. HTTP 429 bypasses this function entirely.
    codes = {'rate_limit_exceeded': 429, 'too_many_requests': 429,
             'invalid_api_key': 401, 'authentication_error': 401,
             'permission_denied': 403, 'context_length_exceeded': 413,
             'request_too_large': 413, 'invalid_request_error': 400,
             'invalid_parameter_error': 400, 'content_filter': 400}
    code = error.get('code')
    return codes.get(code, 500) if isinstance(code, str) else 500


def retry_delay(attempt, status, retry_after=None, *, now=None):
    delay = min(90, (20 if status == 429 else 15) * (attempt + 1))
    if retry_after:
        try:
            server_delay = float(retry_after)
        except (ValueError, TypeError):
            try:
                server_delay = email.utils.parsedate_to_datetime(retry_after).timestamp() - (time.time() if now is None else now)
            except (ValueError, TypeError, OverflowError):
                server_delay = 0
        delay = max(delay, server_delay)
    return max(0, delay)


def balanced_select(parts):
    if not parts:
        return '0'
    if len(parts) == 1:
        return parts[0]
    midpoint = len(parts) // 2
    return f'({balanced_select(parts[:midpoint])}+{balanced_select(parts[midpoint:])})'
