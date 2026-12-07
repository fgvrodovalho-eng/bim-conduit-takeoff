"""Summarize an itemized conduit schedule; all lengths are in metres."""
import argparse
import csv
import sys
from decimal import Decimal, DecimalException
from pathlib import Path


def positive(text):
    number = Decimal(text)
    if not number.is_finite() or number <= 0:
        raise ValueError("expected a positive finite number")
    return number


def takeoff(stream):
    fields = ("element_id", "level", "conduit_type", "diameter_mm", "length_m")
    reader = csv.DictReader(stream, strict=True)
    header = reader.fieldnames or []
    if not set(fields).issubset(header) or len(header) != len(set(header)):
        raise ValueError("Expected unique columns including " + ", ".join(fields))
    seen = set()
    groups = {}
    for row in reader:
        try:
            if None in row or any(not (row[k] or "").strip() for k in fields):
                raise ValueError("missing or unexpected fields")
            uid = row["element_id"].strip()
            if uid in seen:
                raise ValueError(f"duplicate element ID {uid}")
            seen.add(uid)
            key = (row["level"].strip(), row["conduit_type"].strip(), positive(row["diameter_mm"]))
            length = positive(row["length_m"])
        except (ValueError, DecimalException) as exc:
            raise ValueError(f"Line {reader.line_num}: {exc}") from exc
        count, total = groups.get(key, (0, Decimal(0)))
        groups[key] = count + 1, total + length
    return groups


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("schedule", type=Path)
    args = parser.parse_args()
    try:
        with args.schedule.open(encoding="utf-8-sig", newline="") as src:
            groups = takeoff(src)
    except (OSError, ValueError, csv.Error, DecimalException) as error:
        parser.exit(2, f"Invalid schedule: {error}\n")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["level", "conduit_type", "diameter_mm", "segments", "length_m"])
    for (level, kind, size), (count, total) in sorted(groups.items()):
        writer.writerow([level, kind, format(size, "f"), count, format(total, "f")])
