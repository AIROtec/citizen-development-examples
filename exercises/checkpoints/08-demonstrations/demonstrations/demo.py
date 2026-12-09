"""Read-only fictional export comparison and explicit partial-batch demonstration."""
import argparse
import csv
import importlib.util
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("sales", str(ROOT.parent / "numbers/fallback/report.py"))
sales = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sales)


def keyed(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    result = {}
    for row in rows:
        key = row.get("OrderLineID")
        if not key or key in result or any(row.get(k) is None for k in ("Quantity", "DeliveryDate")):
            raise ValueError("Malformed or duplicate order-line data")
        result[key] = row
    return result


def run(output):
    before, after = keyed(ROOT / "orders-before.csv"), keyed(ROOT / "orders-after.csv")
    changes = []
    for key in sorted(set(before) | set(after)):
        if before.get(key) != after.get(key):
            changes.append({"id": key, "before": before.get(key), "after": after.get(key)})
    statuses, total = [], Decimal(0)
    for source in sorted((ROOT / "batch-inputs").glob("*.csv")):
        try:
            report = sales.calculate(source)
            total += Decimal(report["total_eur"])
            statuses.append({"file": source.name, "status": "processed", "total_eur": report["total_eur"]})
        except (ValueError, InvalidOperation, OSError) as exc:
            statuses.append({"file": source.name, "status": "failed", "reason": str(exc)})
    batch = {"complete": all(item["status"] == "processed" for item in statuses),
             "processed_files": sum(item["status"] == "processed" for item in statuses),
             "input_files": len(statuses), "processed_total_eur": str(total), "files": statuses}
    output.mkdir(parents=True, exist_ok=False)
    (output / "comparison.json").write_text(json.dumps(changes, indent=2) + "\n", encoding="utf-8")
    (output / "batch.json").write_text(json.dumps(batch, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    run(args.output)
