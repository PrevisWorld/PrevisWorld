"""Monitor completed judge request groups and notify the current Codex thread."""
import argparse
import json
import os
import socket
import subprocess
import sys
import time
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path

MILESTONES = (25, 50, 75, 100)


def expected_results(tasks_path, work):
    paths = []
    for line in tasks_path.read_text(encoding='utf-8').splitlines():
        if not line.strip():
            continue
        task = json.loads(line)
        manifest_path = Path(task['request_manifest'])
        if not manifest_path.is_absolute():
            manifest_path = tasks_path.parent / manifest_path
        manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
        category, level, case_id = manifest['case_key'].split('/')
        case = Path(task['output']) if task.get('output') else work / category / level / 'results' / task['model'] / 'cases' / case_id
        paths.extend(case / 'requests' / group['group_id'] / 'result.json'
                     for group in manifest['groups'])
    return list(dict.fromkeys(paths))


def save_state(work, state):
    path = work / 'MONITOR_STATUS.json'
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    tmp.replace(path)


def poll(paths, work, emitted):
    complete = sum(path.is_file() for path in paths)
    total = len(paths)
    percent = 100 * complete / total if total else 0
    now = datetime.now(timezone.utc).isoformat()
    for milestone in MILESTONES:
        if total and complete * 100 >= total * milestone and milestone not in emitted:
            event = {'event': 'milestone', 'threshold_percent': milestone,
                     'completed_groups': complete, 'total_groups': total,
                     'percent': percent, 'time': now,
                     'message': f'评审请求组已达到 {milestone}%：{complete}/{total}（{percent:.1f}%）。'}
            with (work / 'monitor_events.jsonl').open('a', encoding='utf-8') as file:
                file.write(json.dumps(event, ensure_ascii=False) + '\n')
            print(json.dumps(event, ensure_ascii=False), flush=True)
            emitted.add(milestone)
    state = {'status': 'complete' if total and complete == total else 'monitoring',
             'pid': os.getpid(), 'updated_at': now, 'completed_groups': complete,
             'total_groups': total, 'percent': percent, 'emitted_milestones': sorted(emitted)}
    return state


@contextmanager
def rpc_connection(socket_path):
    import websocket

    connection = socket.socket(socket.AF_UNIX)
    connection.settimeout(10)
    try:
        connection.connect(str(socket_path))
        ws = websocket.create_connection('ws://localhost/', socket=connection, timeout=10)
        try:
            def call(request_id, method, params):
                ws.send(json.dumps({'id': request_id, 'method': method, 'params': params}))
                deadline = time.monotonic() + 10
                while True:
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        raise TimeoutError(f'{method} response timed out')
                    ws.settimeout(remaining)
                    response = json.loads(ws.recv())
                    if response.get('id') == request_id:
                        if 'error' in response:
                            raise RuntimeError(json.dumps(response['error'], ensure_ascii=False))
                        return response['result']

            call(1, 'initialize', {'clientInfo': {'name': 'clay-progress-monitor', 'version': '1.0'}})
            ws.send(json.dumps({'method': 'initialized'}))
            yield call
        finally:
            ws.close()
    finally:
        connection.close()


def discover_socket(thread_id):
    if not thread_id:
        return None
    for candidate in sorted(Path(f'/tmp/codex-daemon-{os.getuid()}').glob('*')):
        if not candidate.is_socket():
            continue
        try:
            with rpc_connection(candidate) as call:
                thread = call(2, 'thread/read', {'threadId': thread_id, 'includeTurns': False})['thread']
                if thread['status']['type'] in ('active', 'idle'):
                    return candidate
        except Exception:
            continue
    return None


def notify_thread(socket_path, thread_id, state, pending):
    with rpc_connection(socket_path) as call:
        thread = call(2, 'thread/read', {'threadId': thread_id, 'includeTurns': False})['thread']
        if thread['status']['type'] != 'idle':
            return {'status': 'waiting_for_idle', 'thread_status': thread['status']['type']}
        message = (f'后台评审进度通知：已达到 {max(pending)}% 请求组节点；'
                   f'当前 {state["completed_groups"]}/{state["total_groups"]}'
                   f'（{state["percent"]:.1f}%）。'
                   '这是用户已要求的自动进度通知。请只用一句中文向用户报告这个进度，'
                   '无需调用工具，不要停止、重启或修改评审进程。'
                   '请求组完成不代表最终汇总报表已经完成。')
        result = call(3, 'turn/start', {'threadId': thread_id,
                                      'input': [{'type': 'text', 'text': message}]})
        return {'status': 'accepted', 'turn_id': result['turn']['id']}


def process_alive(pid):
    if not pid:
        return False
    path = Path(f'/proc/{pid}/stat')
    return path.is_file() and path.read_text().rsplit(')', 1)[1].split()[0] != 'Z'


def start_monitor(tasks, work):
    work = work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    status = work / 'MONITOR_STATUS.json'
    previous = json.loads(status.read_text(encoding='utf-8')) if status.is_file() else {}
    pid = previous.get('pid')
    if process_alive(pid):
        command = Path(f'/proc/{pid}/cmdline').read_bytes().split(b'\0')
        if str(Path(__file__).resolve()).encode() in command and str(work).encode() in command:
            return pid
    tasks_path = work / 'monitor_tasks.jsonl'
    tasks_path.write_text(''.join(json.dumps(task, ensure_ascii=False) + '\n' for task in tasks), encoding='utf-8')
    command = [sys.executable, str(Path(__file__).resolve()), '--tasks', str(tasks_path),
               '--work', str(work), '--parent-pid', str(os.getpid())]
    with (work / 'monitor.log').open('a', encoding='utf-8') as log:
        child = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=log, stderr=log,
                                 start_new_session=True)
    previous.update(pid=child.pid, status='starting')
    save_state(work, previous)
    print(f'Progress monitor PID {child.pid}; log: {work / "monitor.log"}', flush=True)
    return child.pid


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tasks', type=Path, required=True)
    parser.add_argument('--work', type=Path, required=True)
    parser.add_argument('--poll-seconds', type=float, default=30)
    parser.add_argument('--once', action='store_true')
    parser.add_argument('--codex-socket', type=Path, help='Current Codex app-server Unix socket')
    parser.add_argument('--thread-id', default=os.environ.get('CODEX_THREAD_ID'))
    parser.add_argument('--parent-pid', type=int, help='Stop polling incomplete work after the judge exits')
    args = parser.parse_args()
    if args.poll_seconds <= 0:
        parser.error('--poll-seconds must be positive')
    work = args.work.resolve()
    work.mkdir(parents=True, exist_ok=True)
    paths = expected_results(args.tasks.resolve(), work)
    emitted = set()
    events = work / 'monitor_events.jsonl'
    if events.is_file():
        emitted = {json.loads(line)['threshold_percent']
                    for line in events.read_text(encoding='utf-8').splitlines() if line.strip()}
    previous = work / 'MONITOR_STATUS.json'
    previous_state = json.loads(previous.read_text(encoding='utf-8')) if previous.is_file() else {}
    notification = previous_state.get('notification', {})
    thread_id = args.thread_id or notification.get('thread_id')
    socket_path = args.codex_socket or discover_socket(thread_id)
    if not socket_path and notification.get('thread_id') == thread_id:
        socket_path = notification.get('socket')
    if socket_path and not thread_id:
        parser.error('--codex-socket requires --thread-id or CODEX_THREAD_ID')
    if socket_path:
        import websocket
    accepted = set(previous_state.get('accepted_milestones', []))
    deliveries = work / 'monitor_notifications.jsonl'
    if deliveries.is_file():
        for line in deliveries.read_text(encoding='utf-8').splitlines():
            if line.strip():
                accepted.update(json.loads(line)['milestones'])
    while True:
        state = poll(paths, work, emitted)
        if args.parent_pid and not process_alive(args.parent_pid) and state['status'] != 'complete':
            state['status'] = 'judge_exited_incomplete'
        pending = sorted(emitted - accepted)
        notification = {'socket': str(socket_path) if socket_path else None, 'thread_id': thread_id,
                        'status': 'pending' if pending else 'up_to_date'}
        if socket_path and pending:
            try:
                notification.update(notify_thread(socket_path, thread_id, state, pending))
                if notification['status'] == 'accepted':
                    delivery = {'time': state['updated_at'], 'milestones': pending,
                                'thread_id': thread_id, 'turn_id': notification['turn_id'],
                                'status': 'accepted'}
                    with deliveries.open('a', encoding='utf-8') as file:
                        file.write(json.dumps(delivery, ensure_ascii=False) + '\n')
                    print(json.dumps(delivery, ensure_ascii=False), flush=True)
                    accepted.update(pending)
            except Exception as error:
                notification.update(status='retry_pending', error=f'{type(error).__name__}: {error}')
        elif not socket_path:
            notification['status'] = 'disabled'
        state.update(accepted_milestones=sorted(accepted),
                     pending_milestones=sorted(emitted - accepted), notification=notification)
        save_state(work, state)
        if args.once or (state['status'] in ('complete', 'judge_exited_incomplete')
                         and (not socket_path or emitted <= accepted)):
            break
        time.sleep(args.poll_seconds)


if __name__ == '__main__':
    main()
