---
name: fictional-sales-summary
description: Summarize fictional Completed sales orders when asked to repeat the workshop sales report.
---

# Fictional Sales Summary

Read [the input rules](references/rules.md). Use scripts/report.py with the user's input path and a new output path. Add --monthly for OrderDate monthly totals. Resolve the script relative to this skill folder; resolve input/output paths from the user's working folder. Preserve the checked logic instead of regenerating it for unchanged rules. Stop on execution failure and report its reason. Check that the output was created for the intended input, then explain it in a readable form without changing the facts. Do not silently relax input checks. Repeated column names, missing required columns and inputs with no data rows stop execution. A nonempty input containing only Cancelled orders is valid and produces zero Completed orders with exclusions listed.


For raw or unclear sources, follow [the source workflow](references/source-workflow.md) before reporting; it covers investigation, preparation, decisions and the handoff to Python.


Save a new output and verify source evidence. Do not treat example answers or the
existence of this file as proof of skill activation. Keep user-specific local paths
out of the reusable rules.
