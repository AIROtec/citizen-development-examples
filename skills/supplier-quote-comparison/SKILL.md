---
name: supplier-quote-comparison
description: Compare purchasing quotes from text and spreadsheets against a buyer’s quantities and delivery deadline. Normalize documented terms and run Python to generate a delivered-cost HTML report.
---

Read the purchasing brief and each approved source. Match the item specification, currency, tax basis, shipment terms and quote validity to the proposed order. Ask about differences that could change comparability. Keep originals unchanged.

Create a new case JSON using [the input reference](references/input.md). Record each rate, order increment, conversion factor and freight rule with its source location. Inspect the normalized values against the originals. A missing value requires clarification; zero is appropriate only with supporting evidence.

Run `python3 path/to/scripts/compare.py --check case.json` before generating a report. Read the returned JSON issues, including the field path and source locator where available. For each issue, revisit the cited document and correct only values supported there. If evidence is missing or conflicting, ask the buyer or supplier. Recheck after a correction; stop if the same issue persists without new evidence. A successful check establishes structural and calculation readiness. Spot-check extracted rates and units against their originals.

Use the terminal to run `python3 path/to/scripts/compare.py case.json new-report.html` with an available Python 3 interpreter. Inspect the exit status and open the generated file. Check a pack rounding, a line total and the applied freight against source terms. Explain price, excess quantities and delivery trade-offs. On a validation error, resolve the named input before making a recommendation.

For reuse, explicitly load this file in a fresh conversation and supply the new brief and quotes. Keep case data outside the skill. Install the Python dependency with `python3 -m pip install -r requirements.txt` from the skill folder. Validation uses the bundled [JSON Schema](references/quote-case.schema.json) locally before calculation. The agent checks extracted values against the source documents.
