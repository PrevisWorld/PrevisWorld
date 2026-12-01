'Preserve the native-speed timeline and construct anonymous static evidence without model calls.'
import bisect
import os
import subprocess
from fractions import Fraction
from pathlib import Path
from PIL import Image, ImageDraw
from .core import digest, dump, freeze, read, require, sha


def preserve_packet_durations(path, times, duration):
    # Do not extend the last VFR frame by an encoder's default frame duration; remux only, without re-encoding or changing PTS.
    import av
    path = Path(path)
    temporary = path.with_name('duration_preserved.mp4')
    intervals = [b-a for a, b in zip(times, times[1:])] + [duration-times[-1]]
    count = 0
    with av.open(str(path)) as source, av.open(str(temporary), 'w',
            options={'movflags': '+frag_keyframe+empty_moov+default_base_moof'}) as output:
        stream = output.add_stream_from_template(source.streams.video[0])
        for packet in source.demux(source.streams.video[0]):
            if packet.pts is None:
                continue
            require(count < len(times) and abs(float(packet.pts*packet.time_base)-times[count]) <= .00001,
                    'Remuxed packets do not correspond to original frame PTS')
            packet.duration = round(intervals[count]/float(packet.time_base))
            packet.stream = stream
            output.mux(packet)
            count += 1
    require(count == len(times), 'Remuxed packet count differs')
    temporary.replace(path)


def probe(path):
    import json
    data = json.loads(subprocess.check_output([
        os.environ.get('FFPROBE_BIN', 'ffprobe'), '-v', 'error', '-show_streams', '-show_format',
        '-select_streams', 'v:0', '-show_frames', '-show_entries',
        'frame=best_effort_timestamp_time,pkt_duration_time,duration_time:stream:format', '-of', 'json', str(path)]))
    streams = [s for s in data['streams'] if s['codec_type'] == 'video']
    require(len(streams) == 1, 'No decodable primary video stream')
    frames = data['frames']
    pts = [float(f['best_effort_timestamp_time']) for f in frames]
    require(pts and all(b > a for a, b in zip(pts, pts[1:])), 'PTS missing or not strictly increasing')
    s = streams[0]
    fps = float(Fraction(s['avg_frame_rate']))
    require(fps > 0, 'Invalid frame rate')
    times = [t - pts[0] for t in pts]
    frame_duration = frames[-1].get('duration_time') or frames[-1].get('pkt_duration_time')
    # FFprobe 4.4 may omit packet duration on fragmented MP4 frames. Prefer the
    # selected video stream's recorded end over an average-FPS guess for VFR.
    if frame_duration:
        last_interval = float(frame_duration)
    elif s.get('duration') and float(s['duration']) > times[-1]:
        last_interval = float(s['duration']) - times[-1]
    else:
        last_interval = 1/fps
    meta = {'duration_seconds': times[-1]+last_interval, 'fps': fps, 'frame_count': len(times),
            'width': s['width'], 'height': s['height'], 'pts_origin_seconds': pts[0],
            'audio_policy': 'Audio is not scored; retain the original file and remove audio from the transport copy',
            'container_duration_seconds': float(data['format'].get('duration', 0))}
    return meta, times


def extract_exact_frames(path, wanted, folder):
    """Decode selected frame indices when FFmpeg's select expression is too long."""
    import av
    next_index = 0
    with av.open(str(path)) as source:
        for frame_index, frame in enumerate(source.decode(source.streams.video[0])):
            if frame_index == wanted[next_index]:
                frame.to_image().convert('RGB').save(
                    folder/f'selected_{next_index+1:05d}.jpg',
                    format='JPEG', quality=95, subsampling=0)
                next_index += 1
                if next_index == len(wanted):
                    break
    require(next_index == len(wanted), 'Selected frames could not be fully decoded')


def prepare(path, run, first_only=False, image=False):
    path, run = Path(path), Path(run)
    folder = run/'media'/digest({'sha256': sha(path), 'first_only': first_only, 'image': image})
    folder.mkdir(parents=True, exist_ok=True)
    pp = folder/'prepared.json'
    if pp.exists():
        p = read(pp)
        for v in p['views']:
            require(sha(run/v['path']) == v['sha256'], 'Static evidence cache has changed')
        if p.get('transport'):
            require(sha(run/p['transport']) == p['transport_sha256'], 'Video transport cache has changed')
        return p
    if image:
        with Image.open(path) as im:
            width, height = im.size
            im.convert('RGB').save(folder/'frame0.jpg', quality=97)
        p = {'metadata': {'duration_seconds': 0, 'width': width, 'height': height, 'fps': None,
                          'frame_count': 1, 'pts_origin_seconds': 0},
             'views': [{'id': 'D00', 'path': str((folder/'frame0.jpg').relative_to(run)),
                        'sha256': sha(folder/'frame0.jpg'), 'timestamps': [0]}],
             'source_sha256': sha(path)}
    else:
        meta, times = probe(path)
        dump(folder/'probe.json', {'metadata': meta, 'timestamps_seconds': times})
        overview = sorted({min(bisect.bisect_left(times, t/2), len(times)-1)
                           for t in range(int(times[-1]*2)+1)} | {0, len(times)-1})
        detail = sorted({round(i*(len(times)-1)/7) for i in range(8)})
        wanted = [0] if first_only else sorted(set(overview+detail))
        expr = 'select=' + "'" + '+'.join(f'eq(n,{i})' for i in wanted) + "'"
        (folder/'select.txt').write_text(expr)
        ffmpeg = os.environ.get('FFMPEG_BIN', 'ffmpeg')
        # The FFmpeg expression parser exhausts its own memory on long chains
        # of eq(n,...) terms. PyAV selects the same decoded frame indices.
        if len(expr.encode()) > 900:
            extract_exact_frames(path, wanted, folder)
        else:
            subprocess.run([ffmpeg, '-v', 'error', '-threads', '2', '-i', str(path),
                            '-filter_script:v', str(folder/'select.txt'), '-vsync', '2',
                            '-q:v', '2', '-y', str(folder/'selected_%05d.jpg')], check=True)
        files = {}
        for n, idx in enumerate(wanted, 1):
            dest = folder/f'f{idx:06d}.jpg'
            (folder/f'selected_{n:05d}.jpg').replace(dest)
            files[idx] = dest
        views = []
        if not first_only:
            for page, offset in enumerate(range(0, len(overview), 16)):
                indices = overview[offset:offset+16]
                canvas = Image.new('RGB', (1280, ((len(indices)+3)//4)*202), '#19242e')
                draw = ImageDraw.Draw(canvas)
                for n, idx in enumerate(indices):
                    with Image.open(files[idx]) as im:
                        im.thumbnail((320, 180))
                        x, y = (n%4)*320, (n//4)*202
                        canvas.paste(im, (x+(320-im.width)//2, y+22))
                        draw.text((x+4, y+3), f'frame {idx}  t={times[idx]:.3f}s', fill='white')
                p = folder/f'overview{page:02d}.jpg'
                canvas.save(p, quality=93)
                views.append({'id': f'O{page:02d}', 'path': str(p.relative_to(run)),
                              'sha256': sha(p), 'timestamps': [times[i] for i in indices]})
        for n, idx in enumerate([0] if first_only else detail):
            p = files[idx]
            views.append({'id': f'D{n:02d}', 'path': str(p.relative_to(run)),
                          'sha256': sha(p), 'timestamps': [times[idx]]})
        p = {'metadata': meta, 'views': views, 'source_sha256': sha(path)}
        if not first_only:
            transport = folder/'transport.mp4'
            subprocess.run([ffmpeg, '-v', 'error', '-threads', '2', '-i', str(path), '-an',
                            '-vf', 'setpts=PTS-STARTPTS,scale=960:-2', '-vsync', '0',
                            '-enc_time_base', '1:1000000', '-video_track_timescale', '1000000',
                            '-c:v', 'libx264', '-bf', '0',
                            '-movflags', '+frag_keyframe+empty_moov+default_base_moof',
                            '-preset', 'fast', '-crf', '23', '-threads', '2',
                            '-y', str(transport)], check=True)
            tm, tt = probe(transport)
            require(len(tt) == len(times), 'Transport copy frame count has changed')
            delta = max(abs(a-b) for a, b in zip(times, tt))
            repaired_duration = False
            if delta <= .00001 and abs(tm['pts_origin_seconds']) < .00001 and abs(tm['duration_seconds']-meta['duration_seconds']) >= .001:
                preserve_packet_durations(transport, times, meta['duration_seconds'])
                tm, tt = probe(transport)
                require(len(tt) == len(times), 'Frame count changed after remuxing')
                delta = max(abs(a-b) for a, b in zip(times, tt))
                repaired_duration = True
            require(delta <= .00001 and abs(tm['duration_seconds']-meta['duration_seconds']) < .001
                    and abs(tm['pts_origin_seconds']) < .00001,
                    'Transport copy timeline has changed')
            p.update(transport=str(transport.relative_to(run)), transport_sha256=sha(transport),
                     transport_max_pts_difference_seconds=delta,
                     transport_duration_delta_seconds=tm['duration_seconds']-meta['duration_seconds'],
                     packet_duration_preserved_by_remux=repaired_duration)
    freeze(pp, p)
    return p
