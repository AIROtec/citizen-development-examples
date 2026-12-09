"""Prepared maintenance task-list fallback. Fixed fictional review date, no external services."""
import argparse
import csv
import json
import re
from datetime import datetime, date
from pathlib import Path


def check(source, overdue=False):
    required = {"RecordID", "Task", "Owner", "DueDate", "Status", "Priority"}
    findings, seen = [], set()
    with Path(source).open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames or []
        if not fields:
            raise ValueError("Empty input: no header or task rows")
        duplicates = {field for field in fields if fields.count(field) > 1}
        if duplicates:
            raise ValueError("Duplicate columns: " + ", ".join(sorted(duplicates)))
        if not required.issubset(fields):
            raise ValueError("Missing required columns: " + ", ".join(sorted(required - set(fields))))
        for row in reader:
            key = (row.get("RecordID") or "").strip()
            if not key or key in seen or None in row or any(row[k] is None for k in required):
                raise ValueError("Malformed row, missing or duplicate RecordID")
            seen.add(key)
            issues, due = [], None
            if not row["Task"].strip():
                issues.append("missing Task")
            if not row["Owner"].strip():
                issues.append("missing Owner")
            if not row["DueDate"].strip():
                issues.append("missing DueDate")
            else:
                try:
                    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", row["DueDate"]):
                        raise ValueError("format")
                    due = datetime.strptime(row["DueDate"], "%Y-%m-%d").date()
                except ValueError:
                    issues.append("invalid DueDate")
            if row["Status"] not in ("Open", "Closed"):
                issues.append("invalid Status")
            if row["Priority"] not in ("High", "Normal"):
                issues.append("invalid Priority")
            if overdue and due and row["Status"] == "Open" and due < date(2026, 3, 10):
                issues.append("overdue at fictional review date 2026-03-10")
            if issues:
                findings.append({"id": key, "task": row["Task"].strip(), "issues": issues})
        if not seen:
            raise ValueError("Empty input: no task rows")
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--overdue", action="store_true")
    args = parser.parse_args()
    try:
        if args.output.exists():
            raise ValueError("Choose a new output path")
        findings = check(args.input, args.overdue)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("x", encoding="utf-8") as handle:
            json.dump(findings, handle, indent=2)
            handle.write("\n")
    except (ValueError, OSError) as exc:
        parser.exit(2, "Cannot check records: {}\n".format(exc))


if __name__ == "__main__":
    main()
