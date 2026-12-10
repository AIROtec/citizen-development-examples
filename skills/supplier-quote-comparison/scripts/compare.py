"""Calculate a single-shipment quote comparison from normalized JSON."""
import argparse
import json
import sys
from decimal import Decimal, DecimalException, ROUND_HALF_UP
from html import escape
from pathlib import Path


try:
    from jsonschema import Draft202012Validator
except ImportError:
    sys.exit("Install the skill dependencies with python -m pip install -r requirements.txt")


def invalid_constant(token):
    raise ValueError(f"Invalid JSON numeric literal: {token}")


def number(value, label):
    try:
        n = Decimal(str(value))
    except DecimalException:
        raise ValueError(f"Invalid number: {label}") from None
    if not n.is_finite() or n < 0:
        raise ValueError(f"Expected a nonnegative number: {label}")
    return n


def whole(value, label):
    if type(value) is not int or value < 1:
        raise ValueError(f"Expected a positive integer: {label}")
    return value


def label(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Missing supplier, item code or source reference")
    return escape(value)


def cents(amount):
    return amount.quantize(Decimal(".01"), rounding=ROUND_HALF_UP)


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate field: {key}")
        result[key] = value
    return result


def report(case):
    needs = case["requirements"]
    if not isinstance(needs, dict) or not needs:
        raise ValueError("Provide the required stock codes and quantities")
    deadline = whole(case["deadline_days"], "deadline_days")
    quotes = case["quotes"]
    if not isinstance(quotes, list) or not quotes:
        raise ValueError("Provide at least one quote")
    offers = []
    names = set()
    for q in quotes:
        name = label(q["supplier"])
        if name in names:
            raise ValueError(f"Duplicate supplier or quote: {name}")
        names.add(name)
        if (q["currency"], q["tax_basis"]) != ("EUR", "ex_vat"):
            raise ValueError(f"{name}: confirm EUR before VAT")
        if set(q["items"]) != set(needs):
            raise ValueError(f"{name}: item codes differ from the purchasing brief")
        days = whole(q["days"], "days")
        subtotal = Decimal(0)
        rows = []
        for sku, needed in needs.items():
            whole(needed, sku)
            item = q["items"][sku]
            pack = whole(item["pack"], "pack")
            packs = (needed + pack - 1) // pack
            ordered = packs * pack
            basis = item["basis"]
            if basis == "kg":
                weight = number(item.get("kg_each"), f"{name} {sku} kg_each")
                if weight == 0:
                    raise ValueError(f"{name} {sku}: kg_each must be positive")
                units = ordered * weight
            elif basis == "pack":
                units = packs
            elif basis == "piece":
                units = ordered
            else:
                raise ValueError(f"Unsupported price basis for {sku}")
            rate = number(item["rate"], "rate")
            cost = cents(units * rate)
            subtotal += cost
            rows.append(f"<tr><th>{label(sku)}</th><td>{needed}</td><td>{ordered}</td><td>{units} {basis} × €{rate}</td><td>€{cost:.2f}</td><td>{label(item['source'])}</td></tr>")
        freight = cents(number(q["freight"], "freight"))
        if "free_from" in q and subtotal >= number(q["free_from"], "free_from"):
            freight = Decimal(0)
        total = subtotal + freight
        section = (f"<h2>{name} · €{total:.2f}</h2><p>{days} working days · "
                   f"{'within deadline' if days <= deadline else 'late'}</p>"
                   "<div><table><tr><th>Item</th><th>Needed</th><th>Ordered</th><th>Calculation</th><th>Line cost</th><th>Source</th></tr>"
                   + "".join(rows) + "</table></div>"
                   + f"<p>Goods €{subtotal:.2f} + freight €{freight:.2f} = <b>€{total:.2f}</b> before VAT.</p><p>Terms: {label(q['terms_source'])}</p>")
        offers.append((days <= deadline, total, name, section))
    eligible = [cost for on_time, cost, _, _ in offers if on_time]
    lead = "No offer meets the delivery deadline."
    if eligible:
        best = min(eligible)
        winners = ", ".join(name for ok, cost, name, _ in offers if ok and cost == best)
        lead = f"Lowest delivered price within {deadline} working days: {winners} · €{best:.2f}."
    return ('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>Supplier quote comparison</title><style>body{max-width:60rem;margin:2rem auto;padding:0 1rem;font:17px/1.5 system-ui;color:#183c36}div{overflow:auto}table{border-collapse:collapse}td,th{text-align:left;padding:.5rem;border-bottom:1px solid #acc}</style>'
            + '<main><h1>Supplier quote comparison</h1><p>' + lead + '</p>'
            + ''.join(o[3] for o in offers) + '</main></html>')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Return validation feedback as JSON")
    parser.add_argument("input", type=Path)
    parser.add_argument("output", nargs="?", type=Path)
    args = parser.parse_args()
    if args.check == bool(args.output):
        parser.error("Use --check with only an input, or supply an input and output")
    issues = []
    stage = "input"
    try:
        case = json.loads(args.input.read_text(encoding="utf-8"), parse_float=Decimal, object_pairs_hook=unique, parse_constant=invalid_constant)
        stage = "schema"
        schema_file = Path(__file__).resolve().parents[1] / "references" / "quote-case.schema.json"
        schema = json.loads(schema_file.read_text(encoding="utf-8"))
        for error in Draft202012Validator(schema).iter_errors(case):
            context = error.instance if isinstance(error.instance, dict) else {}
            issues.append(dict(stage=stage, path=error.json_path, problem=error.message,
                               source=context.get("source") or context.get("terms_source"),
                               action="Check the original quote or brief for this field. Ask for clarification if the source is silent."))
        if not issues:
            stage = "comparison"
            html = report(case)
            if args.output:
                stage = "output"
                with args.output.open("x", encoding="utf-8") as out:
                    out.write(html)
    except (ValueError, TypeError, KeyError, OSError, DecimalException) as err:
        actions = {"input": "Check the input file and JSON syntax.", "comparison": "Reconcile the normalized terms and stock codes with the purchasing brief.", "output": "Choose a new writable output file."}
        issues.append(dict(stage=stage, problem=str(err), action=actions.get(stage, "Check the bundled schema.")))
    print(json.dumps({"valid": not issues, "issues": issues}, ensure_ascii=False) if args.check or issues else args.output,
          file=sys.stderr if issues and not args.check else sys.stdout)
    return 2 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
