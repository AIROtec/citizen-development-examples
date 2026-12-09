"""Prepared fictional-sales fallback. Standard library only; inspect before reuse."""
import argparse
import csv
import json
import re
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path


def calculate(source):
    required = {"OrderID", "OrderDate", "DeliveryDate", "Status", "AmountEUR"}
    with Path(source).open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames or []
        if not fields:
            raise ValueError("Empty input: no header or order rows")
        duplicates = {field for field in fields if fields.count(field) > 1}
        if duplicates:
            raise ValueError("Duplicate columns: " + ", ".join(sorted(duplicates)))
        if not required.issubset(fields):
            raise ValueError("Missing required columns: " + ", ".join(sorted(required - set(fields))))
        seen, completed, excluded, months = set(), [], [], {}
        for number, row in enumerate(reader, 2):
            if None in row or any(not row.get(k, "") or not row[k].strip() for k in required):
                raise ValueError("Missing value or malformed row at line {}".format(number))
            order_id = row["OrderID"].strip()
            if order_id in seen:
                raise ValueError("Duplicate OrderID: " + order_id)
            seen.add(order_id)
            for key in ("OrderDate", "DeliveryDate"):
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", row[key]):
                    raise ValueError("Invalid date at line {}".format(number))
                datetime.strptime(row[key], "%Y-%m-%d")
            if row["Status"] not in ("Completed", "Cancelled"):
                raise ValueError("Invalid status at line {}".format(number))
            amount = Decimal(row["AmountEUR"])
            if not amount.is_finite() or amount < 0:
                raise ValueError("Invalid amount at line {}".format(number))
            if row["Status"] == "Completed":
                completed.append(amount)
                month = row["OrderDate"][:7]
                months[month] = months.get(month, Decimal(0)) + amount
            else:
                excluded.append({"id": order_id, "amount": str(amount)})
        if not seen:
            raise ValueError("Empty input: no order rows")
    return {"total_eur": str(sum(completed, Decimal(0))), "count": len(completed),
            "excluded": excluded, "months": {k: str(v) for k, v in sorted(months.items())}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--monthly", action="store_true", help="Include OrderDate monthly totals")
    args = parser.parse_args()
    try:
        if args.output.exists() or args.output.resolve() == args.input.resolve():
            raise ValueError("Choose a new output file; existing files are preserved")
        data = calculate(args.input)
        if not args.monthly:
            data.pop("months")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("x", encoding="utf-8") as handle:
            json.dump(data, handle, indent=2)
            handle.write("\n")
    except (ValueError, InvalidOperation, OSError) as exc:
        parser.exit(2, "Cannot create report: {}\n".format(exc))


if __name__ == "__main__":
    main()
