#!/usr/bin/env python3
"""Validate a filled Sheet4 CSV before writing to Google Sheets."""

import csv
import sys
from pathlib import Path


REQUIRED_HEADERS = [
    "Marker Name",
    "Disease Name",
    "FDA cleared manufacture for autoimmune antibody test device",
    "FDA Decision Summary link",
    "Advailable drug for Disease treatment",
    "is the drug biomarker for treatment same as the test device biomarker?",
    "Research Date/Time",
    "Sources",
    "Sensitivity/Specificity toward disease(s)",
]


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: validate_sheet4_matrix.py <filled_sheet4.csv>", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    with path.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))

    if not rows:
        print("CSV is empty", file=sys.stderr)
        return 1

    headers = rows[0]
    missing = [h for h in REQUIRED_HEADERS if h not in headers]
    if missing:
        print(f"Missing headers: {missing}", file=sys.stderr)
        return 1

    width = len(headers)
    header_index = {h: headers.index(h) for h in REQUIRED_HEADERS}
    errors = []

    for row_number, row in enumerate(rows[1:], start=2):
        if not any(cell.strip() for cell in row):
            continue
        if len(row) != width:
            errors.append(f"row {row_number}: width {len(row)} != {width}")
            continue
        marker = row[header_index["Marker Name"]].strip()
        if not marker:
            errors.append(f"row {row_number}: blank Marker Name")
        for header in REQUIRED_HEADERS[1:]:
            if not row[header_index[header]].strip():
                errors.append(f"row {row_number} {marker}: blank {header}")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    print(f"Sheet4 matrix valid: {len(rows) - 1} populated rows, {width} columns.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
