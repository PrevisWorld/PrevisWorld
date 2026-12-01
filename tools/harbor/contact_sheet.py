#!/usr/bin/env python3
"""Make a timestamped reference contact sheet; never a render/compositing input."""
import argparse
import json
import math
from pathlib import Path
import subprocess
import tempfile

from PIL import Image, ImageDraw


def make_sheet(video, output, start=0.0, end=None, count=24, width=320):
    probe = json.loads(subprocess.check_output([
        'ffprobe', '-v', 'error', '-show_format', '-show_streams', '-of', 'json', str(video)]))
    stream = next(s for s in probe['streams'] if s['codec_type'] == 'video')
    duration = float(stream.get('duration') or probe['format']['duration'])
    a, b = map(float, stream['avg_frame_rate'].split('/'))
    fps = a / b
    last = max(0, duration - 1 / fps)
    end = min(last, last if end is None else end)
    if not 0 <= start <= end or count < 1:
        raise ValueError('Invalid time interval or frame count')
    columns = min(4, count)
    rows = math.ceil(count / columns)
    height = round(width * stream['height'] / stream['width'])
    canvas = Image.new('RGB', (columns * width, rows * (height + 28)), 'white')
    draw = ImageDraw.Draw(canvas)
    samples = []
    with tempfile.TemporaryDirectory(prefix='clay-sheet-') as tmp:
        for i in range(count):
            requested = start + (end - start) * i / max(1, count - 1)
            index = math.floor(requested * fps + 0.5)
            timestamp = min(last, index / fps)
            frame = Path(tmp) / f'{i}.png'
            subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(timestamp), '-i', str(video),
                            '-frames:v', '1', '-vf', f'scale={width}:{height}', '-threads', '1',
                            '-y', str(frame)], check=True)
            x, y = i % columns * width, i // columns * (height + 28)
            draw.text((x + 5, y + 5), f'{timestamp:.3f} s | frame {index + 1}', fill='black')
            with Image.open(frame) as image:
                canvas.paste(image.convert('RGB'), (x, y + 28))
            samples.append({'source_frame_index_0based': index, 'timestamp_seconds': timestamp})
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(output, 'JPEG', quality=90)
    metadata = {'purpose': 'agent reference preview only', 'duration_s': duration,
                'fps': fps, 'samples': samples}
    output.with_suffix('.json').write_text(json.dumps(metadata, indent=2) + '\n')
    return metadata


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--video', type=Path, default=Path('/workspace/reference/reference.mp4'))
    parser.add_argument('--output', type=Path, default=Path('/workspace/work/contact_sheet.jpg'))
    parser.add_argument('--start', type=float, default=0)
    parser.add_argument('--end', type=float)
    parser.add_argument('--count', type=int, default=24)
    args = parser.parse_args()
    make_sheet(args.video, args.output, args.start, args.end, args.count)
