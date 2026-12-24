#!/usr/bin/env python3
"""Package only the existing maintainer-selected review images. No network/deps."""
import argparse
import hashlib
import json
from pathlib import Path
import struct
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'reviewer-samples' / 'fuel-event-october-2026'
FILES = ('01-pump-display.jpg', '02-odometer.jpg', '03-trip-display.jpg')

def prepare_jpeg(data):
    """Strip header metadata losslessly; preserve compressed image scan bytes."""
    if not data.startswith(b'\xff\xd8'):
        raise ValueError('Expected JPEG')
    pos = 2
    dimensions = None
    parts = [data[:2]]
    while pos < len(data):
        begin = pos
        if data[pos] != 255:
            raise ValueError('Invalid JPEG marker')
        while data[pos] == 255:
            pos += 1
        marker = data[pos]
        pos += 1
        if marker == 0xDA:
            if dimensions is None:
                raise ValueError('JPEG dimensions missing')
            # These pinned source files are baseline JPEGs with all metadata in
            # the header. Preserve the whole scan and EOI without re-encoding.
            parts.append(data[begin:])
            return b''.join(parts), dimensions
        if marker == 0xD9:
            raise ValueError('JPEG image scan missing')
        if marker in (0x01, *range(0xD0, 0xD8)):
            parts.append(data[begin:pos])
            continue
        length = int.from_bytes(data[pos:pos + 2], 'big')
        if length < 2 or pos + length > len(data):
            raise ValueError('Invalid JPEG length')
        payload = data[pos + 2:pos + length]
        pos += length
        if marker in (0xC0, 0xC1, 0xC2):
            if marker != 0xC0:
                raise ValueError('Only the pinned baseline review JPEGs are supported')
            height, width = struct.unpack('>HH', payload[1:5])
            dimensions = (width, height)
        if marker not in (0xE1, 0xED, 0xFE):
            parts.append(data[begin:pos])
    raise ValueError('Incomplete JPEG')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    manifest = json.loads((SOURCE / 'manifest.json').read_text())
    rows = manifest['files']
    if manifest['schemaVersion'] != 1 or tuple(row['file'] for row in rows) != FILES:
        raise ValueError('Unexpected review kit inventory')
    entries = {}
    for row in rows:
        path = SOURCE / row['file']
        if path.is_symlink() or path.stat().st_size > 10_000_000:
            raise ValueError('Unexpected image source')
        data = path.read_bytes()
        if (hashlib.sha256(data).hexdigest() != row['sha256'] or len(data) != row['bytes']
                or prepare_jpeg(data)[1] != (row['width'], row['height'])):
            raise ValueError('Review image differs from approved manifest')
        prepared, _ = prepare_jpeg(data)
        if hashlib.sha256(prepared).hexdigest() != row['preparedSha256']:
            raise ValueError('Prepared JPEG differs from manifest')
        if prepare_jpeg(prepared)[0] != prepared:
            raise ValueError('Prepared JPEG still contains removable metadata')
        entries[row['file']] = prepared
    for name in ('README.txt', 'manifest.json'):
        entries[name] = (SOURCE / name).read_bytes()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    archive = args.output_dir / 'mangogarage-app-review-fuel-sample.zip'
    # Exclusive creation avoids overwriting a release artifact from another run.
    with zipfile.ZipFile(archive, 'x', compression=zipfile.ZIP_DEFLATED) as kit:
        for name, data in entries.items():
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 5, 12, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            kit.writestr(info, data)
    with zipfile.ZipFile(archive) as kit:
        if kit.testzip() is not None or set(kit.namelist()) != set(entries):
            raise ValueError('Archive integrity check failed')
    print(f'Prepared {archive}: three verified JPEGs, README and manifest. No upload performed.')

if __name__ == '__main__':
    main()
