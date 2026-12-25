"""Check required fields in the training test case dataset."""
import csv
from pathlib import Path

with Path(__file__).with_name("cases.csv").open(encoding="utf-8-sig", newline="") as source:
    cases = list(csv.DictReader(source))
if not cases or any(not all(case.get(key) for key in ("id", "profile", "scenario")) for case in cases):
    raise SystemExit("Invalid test case dataset")
print(f"Validated test cases: {len(cases)}")
