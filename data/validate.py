import csv
import json
from pathlib import Path

base = Path(__file__).resolve().parent
with (base / "parts.csv").open(encoding="utf-8", newline="") as source:
    rows = list(csv.DictReader(source))

assert len(rows) == 4
for row in rows:
    assert int(row["id"]) > 0
    assert float(row["price"]) >= 0
    assert int(row["stock"]) >= 0

cases = json.loads((base / "test_cases.json").read_text(encoding="utf-8"))
assert any(case["case"] == "valid-positive-stock" for case in cases)
assert any(case["case"] == "valid-zero-stock" for case in cases)
assert any(case["case"] == "invalid-negative-price" for case in cases)
print("Test data validation passed")

assert False, "intentional CI failure check"
