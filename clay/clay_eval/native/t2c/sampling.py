"""Checkpoint source-frame sampling and video decoding."""
import json
import math
import subprocess
import tempfile
from fractions import Fraction
from pathlib import Path
from judge_transport import balanced_select

EPS = 1e-7
SEGMENT_FIELDS = ('start', 'end', 'fps', 'kind', 'reason', 'scope_role')
FRAME_SELECTION = dict(base='nearest_source_frame_half_up',
                       dense='all_source_frames_in_interval',
                       boundary='floor_and_ceil_source_frames')
SAMPLING_FIELDS = ('time_unit', 'segments', 'grid_origin_seconds',
                   'interval_padding_applied', 'padding_seconds', 'boundary_times',
                   'frame_selection', 'clip_to_video', 'deduplicate_source_frames')


def sampling_object(segments, boundary_times):
    return dict(time_unit='seconds', segments=segments, grid_origin_seconds=0,
                interval_padding_applied=True, padding_seconds=0.5,
                boundary_times=sorted(set(boundary_times)),
                frame_selection=dict(FRAME_SELECTION), clip_to_video=True,
                deduplicate_source_frames=True)


def validate_sampling(sampling):
    if not isinstance(sampling, dict) or set(sampling) != set(SAMPLING_FIELDS):
        raise ValueError('sampling must be the normalized sampling object')
    expected = sampling_object(sampling['segments'], sampling['boundary_times'])
    if sampling != expected:
        raise ValueError('sampling policy or boundary ordering differs from the normalized schema')
    for segment in sampling['segments']:
        if set(segment) != set(SEGMENT_FIELDS):
            raise ValueError(f'Segment must contain exactly {SEGMENT_FIELDS}: {segment}')
        if (not all(math.isfinite(segment[key]) for key in ('start', 'end', 'fps')) or
                segment['end'] < segment['start'] or segment['fps'] <= 0):
            raise ValueError(f'Invalid sampling segment: {segment}')
        if segment['kind'] not in ('base', 'dense'):
            raise ValueError(f'Unknown segment kind: {segment["kind"]}')
        if not isinstance(segment['reason'], str):
            raise ValueError('Segment reason must be a string')
    if not all(math.isfinite(time) for time in sampling['boundary_times']):
        raise ValueError('boundary_times must contain finite seconds')


def frame_indices(sampling, video_metadata):
    validate_sampling(sampling)
    if video_metadata.get('availability', 'available') != 'available':
        raise ValueError('Source video metadata is unavailable')
    source_fps = video_metadata['source_fps']
    count = video_metadata['source_frame_count']
    duration = video_metadata['duration_seconds']
    if source_fps <= 0 or count < 0 or duration < 0:
        raise ValueError('Invalid source video metadata')
    frames = set()
    for segment in sampling['segments']:
        if segment['kind'] == 'dense' and abs(segment['fps'] - source_fps) > EPS:
            raise ValueError(f'Dense fps {segment["fps"]} must equal native source fps {source_fps}')
        start, end = max(0, segment['start']), min(duration, segment['end'])
        if start > end or count == 0:
            continue
        if segment['kind'] == 'dense':
            first = max(0, math.ceil(start * source_fps - EPS))
            last = min(count - 1, math.floor(end * source_fps + EPS))
            frames.update(range(first, last + 1))
        else:
            declared_fps = segment['fps']
            first = math.ceil(start * declared_fps - EPS)
            last = math.floor(end * declared_fps + EPS)
            for tick in range(first, last + 1):
                index = math.floor(tick * source_fps / declared_fps + 0.5 + EPS)
                if 0 <= index < count and start - EPS <= index / source_fps <= end + EPS:
                    frames.add(index)
    if count:
        for time in sampling['boundary_times']:
            value = time * source_fps
            for index in (math.floor(value + EPS), math.ceil(value - EPS)):
                frames.add(min(count - 1, max(0, index)))
    return sorted(frames)


def group_frame_indices(members, video):
    frames = set()
    for member in members:
        frames.update(frame_indices(member['sampling'], video))
    return sorted(frames)


def continuous_frame_ranges(sampling, video):
    """Merge sampled time intervals and boundary spans for separate contact sheets."""
    fps, count = video['source_fps'], video['source_frame_count']
    if not count:
        return []
    spans = []
    for segment in sampling['segments']:
        start, end = max(0, segment['start']), min(video['duration_seconds'], segment['end'])
        if start <= end:
            spans.append((min(count - 1, max(0, math.floor(start * fps + EPS))),
                          min(count - 1, math.ceil(end * fps - EPS))))
    for boundary in sampling['boundary_times']:
        spans.append((min(count - 1, max(0, math.floor(boundary * fps + EPS))),
                      min(count - 1, max(0, math.ceil(boundary * fps - EPS)))))
    merged = []
    for start, end in sorted(spans):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(end, merged[-1][1])
        else:
            merged.append([start, end])
    return merged


def probe_video(path):
    path = str(path)
    result = subprocess.run(
        ['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
         'stream=duration,r_frame_rate,avg_frame_rate,nb_frames,width,height:format=duration',
         '-of', 'json', path], capture_output=True, text=True)
    if result.returncode:
        return dict(video_path=path, availability='missing_or_unreadable', error=result.stderr.strip())
    data = json.loads(result.stdout)
    stream = data['streams'][0]
    rate = stream.get('avg_frame_rate') or stream.get('r_frame_rate')
    if rate in ('0/0', '0'):
        rate = stream['r_frame_rate']
    fps = float(Fraction(rate))
    duration = float(stream.get('duration') or data['format']['duration'])
    frame_count = stream.get('nb_frames')
    if frame_count in (None, 'N/A'):
        frame_count = round(duration * fps)
        frame_count_source = 'duration_times_fps'
    else:
        frame_count = int(frame_count)
        frame_count_source = 'stream_nb_frames'
    return dict(video_path=path, availability='available', duration_seconds=duration,
                source_fps=fps, source_fps_fraction=rate, source_frame_count=frame_count,
                source_frame_count_source=frame_count_source,
                width=stream.get('width'), height=stream.get('height'))



def decode_source_frames(video_path, indices, output):
    """Write selected original frames as frame_<source index>.png in order."""
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    if not indices:
        return []
    with tempfile.TemporaryDirectory(prefix='checkpoint_frames_', dir=output) as temporary:
        directory = Path(temporary)
        selection = balanced_select([f'eq(n,{index})' for index in indices])
        filter_path = directory / 'select.txt'
        filter_path.write_text(f"select='{selection}'", encoding='utf-8')
        subprocess.run(['ffmpeg', '-v', 'error', '-threads', '2', '-filter_threads', '1', '-i', str(video_path), '-map', '0:v:0',
                        '-filter_script:v', str(filter_path), '-vsync', '0',
                        '-threads:v', '1', '-start_number', '0', str(directory / 'decoded_%09d.png')], check=True)
        decoded = sorted(directory.glob('decoded_*.png'))
        if len(decoded) != len(indices):
            raise ValueError(f'Decoded {len(decoded)} frames; expected {len(indices)}')
        paths = []
        for source, index in zip(decoded, indices):
            destination = output / f'frame_{index:09d}.png'
            source.replace(destination)
            paths.append(destination)
    return paths
