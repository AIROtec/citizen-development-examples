# Before the clean CSV exists

Locate the source and record origin, version/capture time and requested scope.
Inspect the capture and its documentation. For the fictional semicolon export
with Order, Ordered, Delivered, State and NetEUR, use export-format.md and
scripts/prepare_sales.py. For an already normalized OrderID/OrderDate input,
use scripts/report.py directly after checking its contract. Do not apply a known
format conversion to a different export without investigating its definition.

prepare_sales.py takes INPUT.csv NEW_OUTPUT_DIRECTORY and optional --decisions
DECISIONS.json. An unresolved status saves audit.json and exits without normalized.csv.
Read the issues, seek row-specific evidence, and ask when meaning remains unclear.
A decision maps an order ID to status (Completed or Cancelled), source and reason.
Do not invent those fields. Verify the source supports the interpretation; the
script only checks the decision's structure. Do not reuse a row decision on another ID.

After resolution, rerun into a new directory, inspect raw-to-normalized changes
in audit.json, then run report.py on normalized.csv. Explain the calculated facts,
exclusions and decision evidence. Preserve raw capture, audit and row decisions
with the working method. No live retrieval tool or source facts are supplied by
the skill itself. Python can retrieve a known endpoint if access is already set up;
otherwise use available agent tools or a supplied export.
