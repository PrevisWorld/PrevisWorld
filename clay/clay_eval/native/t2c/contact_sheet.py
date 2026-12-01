#!/usr/bin/env python3
"""Timestamped contact sheets with a 48-pixel header above each complete frame.

Input JSON is an array of frames with image_path, source_frame_index,
timestamp_seconds, and interval_index. Different intervals use separate pages.
"""
import argparse
import json
from itertools import groupby
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

CONTACT_SHEET = {'columns': 4, 'rows': 4, 'frame_resolution': 'native',
                 'header_height': 48, 'jpeg_quality': 95, 'jpeg_subsampling': 0,
                 'pagination': 'continuous_intervals_full_rectangles'}

def contact_sheet_grid(count):
    """Choose the largest filled rectangle with at most four rows and columns."""
    _, _, columns, rows = max((columns * rows, -abs(columns - rows), columns, rows)
                             for columns in range(1, 5) for rows in range(1, 5)
                             if columns * rows <= count)
    return columns, rows


def compose_contact_sheet(out, frames, columns, rows):
    """Place selected source frames in a filled, timestamped contact sheet."""
    out = Path(out)
    if out.exists():
        return out
    if len(frames) != columns * rows:
        raise ValueError('Contact sheet dimensions must match the selected frame count')
    sizes = []
    for frame in frames:
        with Image.open(frame['image_path']) as source:
            sizes.append(source.size)
    width = max(size[0] for size in sizes)
    height = max(size[1] for size in sizes)
    header = CONTACT_SHEET['header_height']
    cell_height = header + height
    canvas = Image.new('RGB', (columns * width, rows * cell_height), (22, 24, 28))
    draw = ImageDraw.Draw(canvas)
    for index, frame in enumerate(frames):
        x, y = (index % columns) * width, (index // columns) * cell_height
        draw.rectangle((x, y, x + width - 1, y + header - 1), fill='white')
        label = f'frame {frame["source_frame_index"]} | {frame["timestamp_seconds"]:.6f} s'
        try:
            font = ImageFont.truetype('DejaVuSans-Bold.ttf', 24)
            while font.getlength(label) > width - 16 and font.size > 1:
                font = ImageFont.truetype('DejaVuSans-Bold.ttf', font.size - 1)
        except OSError:
            font = ImageFont.load_default()
        draw.text((x + 8, y + header // 2), label,
                  fill='black', font=font, anchor='lm')
        with Image.open(frame['image_path']) as source:
            canvas.paste(source.convert('RGB'), (x + (width - source.width) // 2,
                                                y + header + (height - source.height) // 2))
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(out.stem + '.tmp.jpg')
    canvas.save(tmp, 'JPEG', quality=CONTACT_SHEET['jpeg_quality'],
                subsampling=CONTACT_SHEET['jpeg_subsampling'], optimize=True)
    tmp.replace(out)
    return out



def make_contact_sheets(frames, output_dir):
    """Build filled grids of up to 4x4 frames, keeping time intervals separate."""
    output_dir = Path(output_dir)
    pages = []
    ordered = sorted(frames, key=lambda frame: (frame['interval_index'], frame['source_frame_index']))
    for interval, members in groupby(ordered, key=lambda frame: frame['interval_index']):
        members = list(members)
        position = 0
        while position < len(members):
            columns, rows = contact_sheet_grid(len(members) - position)
            cells = members[position:position + columns * rows]
            index = len(pages)
            path = compose_contact_sheet(output_dir / f'contact_sheet_native_q{CONTACT_SHEET["jpeg_quality"]}_{index:04d}.jpg',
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
