import csv
import json
from pathlib import Path

source = Path("data.json")
destination = Path("output.csv")

with source.open(encoding="utf-8") as file:
    rows = json.load(file)

if not isinstance(rows, list) or not rows:
    raise SystemExit("data.json must contain a non-empty list of objects.")

fieldnames = list(dict.fromkeys(key for row in rows for key in row))
with destination.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print(f"Converted {len(rows)} records to {destination}")
