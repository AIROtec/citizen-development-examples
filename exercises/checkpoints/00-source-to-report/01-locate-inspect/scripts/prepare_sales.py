"""Prepare the documented fictional export; never infer ambiguous order status."""
import argparse
import csv
import json
import re
from datetime import datetime
from pathlib import Path


def prepare(source, decisions):
    required = {"Order", "Ordered", "Delivered", "State", "NetEUR"}
    rows, changes, issues, seen, used = [], [], [], set(), set()
    with source.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle, delimiter=";")
        fields = reader.fieldnames or []
        if len(fields) != len(set(fields)):
            raise ValueError("Duplicate columns in source")
        if not required.issubset(fields):
            raise ValueError("Missing export columns; inspect the source and format description")
        for raw in reader:
            if None in raw or any(raw[k] is None or not raw[k].strip() for k in required):
                raise ValueError("Missing value or malformed source row")
            key = raw["Order"].strip()
            if key in seen:
                raise ValueError("Duplicate order ID: " + key)
            seen.add(key)
            dates = {}
            for name in ("Ordered", "Delivered"):
                if not re.fullmatch(r"\d{2}/\d{2}/\d{4}", raw[name]):
                    raise ValueError("Invalid documented date format for " + key)
                dates[name] = datetime.strptime(raw[name], "%d/%m/%Y").strftime("%Y-%m-%d")
            if not re.fullmatch(r"\d+,\d{2}", raw["NetEUR"]):
                raise ValueError("Invalid documented EUR amount for " + key)
            status = {"DONE": "Completed", "VOID": "Cancelled"}.get(raw["State"])
            decision = None
            if status is None:
                decision = decisions.get(key)
                if decision is None:
                    issues.append({"id": key, "field": "Status", "source_value": raw["State"],
                                   "reason": "Meaning unresolved: inspect row-specific evidence or ask"})
                elif (not isinstance(decision, dict) or decision.get("status") not in ("Completed", "Cancelled")
                      or any(not isinstance(decision.get(k), str) or not decision[k].strip() for k in ("source", "reason"))):
                    raise ValueError("Decision needs a valid status, source and reason for " + key)
                else:
                    status = decision["status"]
                    used.add(key)
            row = {"OrderID": key, "OrderDate": dates["Ordered"], "DeliveryDate": dates["Delivered"],
                   "Status": status, "AmountEUR": raw["NetEUR"].replace(",", ".")}
            rows.append(row)
            changes.append({"id": key, "source": raw, "prepared": row, "decision": decision})
    if not seen:
        raise ValueError("Empty export: no order rows")
    if set(decisions) - used:
        raise ValueError("Unused decisions: wrong input or unnecessary override: " + ", ".join(sorted(set(decisions) - used)))
    audit = {"input_file": source.name, "input_rows": len(rows), "ready": not issues,
             "issues": issues, "changes": changes,
             "decision_check": "Source/reason fields checked for presence; their truth must be checked against the source"}
    return rows, audit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path, help="New directory for audit and, if resolved, normalized.csv")
    parser.add_argument("--decisions", type=Path)
    args = parser.parse_args()
    try:
        if args.output.exists():
            raise ValueError("Choose a new output directory; existing results are preserved")
        decisions = json.loads(args.decisions.read_text(encoding="utf-8-sig")) if args.decisions else {}
        if not isinstance(decisions, dict):
            raise ValueError("Decisions must map order IDs to status, source and reason")
        rows, audit = prepare(args.input, decisions)
        args.output.mkdir(parents=True, exist_ok=False)
        (args.output / "audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")
        if not audit["ready"]:
            parser.exit(2, "Preparation blocked: inspect audit.json; no normalized file or report created\n")
        with (args.output / "normalized.csv").open("x", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=["OrderID", "OrderDate", "DeliveryDate", "Status", "AmountEUR"])
            writer.writeheader()
            writer.writerows(rows)
        print("Prepared normalized.csv and audit.json; verify changes before calculating")
    except (ValueError, OSError) as exc:
        parser.exit(2, "Cannot prepare source: {}\n".format(exc))


if __name__ == "__main__":
    main()
