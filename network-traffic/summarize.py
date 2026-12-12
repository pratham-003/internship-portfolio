"""Summarize an offline CSV of synthetic frame labels and byte lengths."""

import csv
from collections import Counter
from pathlib import Path


def summarize(rows):
    """Count each frame once and total its bytes by protocol."""
    seen = set()
    frames = Counter()
    sizes = Counter()
    for line, row in enumerate(rows, start=2):
        try:
            frame_id = int(row["frame_id"])
            size = int(row["frame_bytes"])
            protocol = (row["protocol"] or "").strip().upper()
        except (KeyError, TypeError, ValueError) as error:
            raise ValueError(f"Row {line}: expected frame_id, protocol, frame_bytes") from error
        if frame_id <= 0 or not protocol or size <= 0:
            raise ValueError(f"Row {line}: use a positive ID and byte count, and a label")
        if frame_id in seen:
            raise ValueError(f"Row {line}: duplicate frame {frame_id}")
        seen.add(frame_id)
        frames[protocol] += 1
        sizes[protocol] += size

    if not frames:
        raise ValueError("No frames to summarize")
    total_bytes = sum(sizes.values())
    return [
        (name, count, count / len(seen), sizes[name], sizes[name] / total_bytes)
        for name, count in frames.most_common()
    ]


def main():
    path = Path(__file__).with_name("frames.csv")
    with path.open(encoding="utf-8", newline="") as source:
        report = summarize(csv.DictReader(source))
    print("Protocol     Frames    Frame share      Bytes    Byte share")
    for label, count, share, size, byte_share in report:
        print(f"{label:<10} {count:>8} {share:>14.1%} {size:>10,} {byte_share:>13.1%}")


if __name__ == "__main__":
    main()
