# 02-blocked — agent and Python workflow

Copy this entire folder. No earlier checkpoint or conversation is needed.
Inspect source-review.md and the source files. Write your own requests.
Read retrieval.md for internal-file, public-download and document-source variants.
execution.txt records the local preparation run; outputs/ contains its saved artifacts.

## Resume

Use the workshop Python executable; run from this copied folder:

```text
python scripts/prepare_sales.py sources/orders-first.csv my-preparation
```

The unresolved run stops with audit.json only. Find evidence, make a row-specific decision, then rerun into a NEW directory using --decisions worked-decisions/first.json if that supplied decision matches the source.

Inspect CHECKS.md and compare actual artifacts with sources. Pick a new output
name for each attempt. A saved old report is not evidence that the new run worked.
Copilot locates, investigates and explains; Python applies the specified rules.
You resolve meaning when evidence is insufficient. Neither a Python dependency
installation nor a live business-system connection is needed for this example.
