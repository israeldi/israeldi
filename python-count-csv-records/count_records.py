"""Count physical lines and data records in the practice CSV."""

import csv
import sys
from pathlib import Path


def inspect_csv(path):
    with path.open(encoding="utf-8", newline="") as source:
        physical_lines = sum(1 for _ in source)
        source.seek(0)
        reader = csv.DictReader(source)
        records = [(row["item"], reader.line_num) for row in reader]
    return physical_lines, records


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("inspection.csv")
    physical_lines, records = inspect_csv(path)
    print(f"{physical_lines} physical lines, {len(records)} data records")
    for item, end_line in records:
        print(f"{item} ends on line {end_line}")
