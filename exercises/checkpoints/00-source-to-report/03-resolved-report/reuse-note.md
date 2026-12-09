# Saved combined method

Goal: a traceable Completed-order report from a source export that needs interpretation.
Locate: sources/INDEX.md, the chosen export and its format/status evidence.
Inspect: preserve the original; distinguish format conversion from unresolved meaning.
Decide: record a status with its source and reason only for the relevant order ID.
Execute: python scripts/prepare_sales.py sources/orders-first.csv my-preparation --decisions worked-decisions/first.json; then run report.py as shown in README.md.
Check: source-review.md → decision record → outputs/audit.json → normalized.csv → report.json.
Explain: use the calculated facts and disclose exclusions; outputs/result.md is a worked example.
Repeat: use the next source and its own row-specific evidence; reuse Python rules, not old facts.
Limits: local fictional captures; retrieval tools, live Copilot and semantic judgment were not tested.
Fill in your actual source location, capture/version, Python executable, output path and help contact.
