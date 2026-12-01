#!/usr/bin/env python3
"""Timestamped 4x4 contact sheets at the source frame resolution.

Input JSON is an array of frames with image_path, source_frame_index,
timestamp_seconds, and interval_index. Different intervals use separate pages.
"""
import argparse
import json
from itertools import groupby
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

CONTACT_SHEET = {'columns': 4, 'rows': 4,
                 'header_height': 48, 'jpeg_quality': 88,
                 'pagination': 'continuous_intervals_up_to_16_tiles'}

def contact_sheet_grid(count):
    """Fit up to sixteen frames on one page, allowing empty cells on the last page."""
    _, _, _, columns, rows = min((columns * rows - count, abs(columns - rows), -columns, columns, rows)
                                for columns in range(1, 5) for rows in range(1, 5)
                                if columns * rows >= count)
    return columns, rows


def compose_contact_sheet(out, frames, columns, rows):
    """Place selected source frames in a timestamped contact sheet."""
    out = Path(out)
    if out.exists():
        return out
    if not 0 < len(frames) <= columns * rows:
        raise ValueError('Contact sheet cannot exceed its grid capacity')
    with Image.open(frames[0]['image_path']) as first:
        width, height = first.size
    for frame in frames[1:]:
        with Image.open(frame['image_path']) as source:
            if source.size != (width, height):
                raise ValueError('all frames in one contact sheet must share the original video resolution')
    header = CONTACT_SHEET['header_height']
    cell_height = header + height
    canvas = Image.new('RGB', (columns * width, rows * cell_height), (22, 24, 28))
    draw = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype('DejaVuSans-Bold.ttf', 24)
    except OSError:
        font = ImageFont.load_default()
    for index, frame in enumerate(frames):
        x, y = (index % columns) * width, (index // columns) * cell_height
        draw.rectangle((x, y, x + width - 1, y + header - 1), fill='white')
        draw.text((x + 8, y + header // 2),
                  f'frame {frame["source_frame_index"]} | {frame["timestamp_seconds"]:.3f} s',
                  fill='black', font=font, anchor='lm')
        with Image.open(frame['image_path']) as source:
            canvas.paste(source.convert('RGB'), (x, y + header))
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(out.stem + '.tmp.jpg')
    canvas.save(tmp, 'JPEG', quality=CONTACT_SHEET['jpeg_quality']); tmp.replace(out)
    return out



def compose_reference_pair(reference, render, target_time, source_index, source_time, out):
    """Compare an in-output reference with the nearest render frame at its target time."""
    out = Path(out)
    if out.exists():
        return out
    with Image.open(reference) as target:
        ref_width, ref_height = target.size
    with Image.open(render) as candidate:
        render_width, render_height = candidate.size
    header, gap = 48, 12
    canvas = Image.new('RGB', (ref_width + render_width + gap,
                               max(ref_height, render_height) + header), 'white')
    draw = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype('DejaVuSans-Bold.ttf', 22)
    except OSError:
        font = ImageFont.load_default()
    labels = (f'REFERENCE {target_time:.3f}s',
              f'RENDER frame {source_index} @ {source_time:.3f}s'
              if source_index >= 0 else f'RENDER ENDED @ {target_time:.3f}s')
    for x, path, label in ((0, reference, labels[0]), (ref_width + gap, render, labels[1])):
        draw.text((x + 8, header // 2), label, fill='black', font=font, anchor='lm')
        with Image.open(path) as source:
            canvas.paste(source.convert('RGB'), (x, header))
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(out.stem + '.tmp.jpg')
    canvas.save(tmp, 'JPEG', quality=88); tmp.replace(out)
    return out


def make_contact_sheets(frames, output_dir):
    """Build pages of up to 4x4 unscaled frames, keeping time intervals separate."""
    output_dir = Path(output_dir)
    pages = []
    ordered = sorted(frames, key=lambda frame: (frame['interval_index'], frame['timestamp_seconds'], frame['source_frame_index']))
    for interval, members in groupby(ordered, key=lambda frame: frame['interval_index']):
        members = list(members)
        position = 0
        while position < len(members):
            cells = members[position:position + 16]
            columns, rows = contact_sheet_grid(len(cells))
            index = len(pages)
            path = compose_contact_sheet(output_dir / f'contact_sheet_{index:04d}.jpg',
                                         cells, columns, rows)
            pages.append({'montage_index': index, 'interval_index': interval,
                          'grid_columns': columns, 'grid_rows': rows,
                          'image_path': str(path.resolve()), 'frames': cells})
            position += len(cells)
    return pages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--frames', type=Path, required=True, help='JSON array of selected frames')
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    frames = json.loads(args.frames.read_text(encoding='utf-8'))
    for frame in frames:
        image = Path(frame['image_path'])
        frame['image_path'] = str((args.frames.resolve().parent / image).resolve())
    pages = make_contact_sheets(frames, args.output_dir)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / 'montages.json').write_text(
        json.dumps(pages, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'{len(frames)} frames -> {len(pages)} contact sheets: {args.output_dir.resolve()}')


if __name__ == '__main__':
    main()
