---
name: fictional-maintenance-check
description: Check fictional maintenance tasks for missing details and overdue work using the workshop rules.
---

# Fictional Maintenance Check

Read [the input rules](references/rules.md). Use scripts/check_records.py with the user's input path and a new output path. Add --overdue for the fixed fictional review-date check (10 March 2026). Resolve the script relative to this skill folder; resolve input/output paths from the user's working folder. Preserve the checked logic instead of regenerating it for unchanged rules. Stop on execution failure and report its reason. Check that the output was created for the intended input, then explain it in a readable form without changing the facts. Do not silently relax input checks. Repeated column names, missing required columns and inputs with no data rows stop execution. Report a blank Task name as a row finding; never invent it.





Save a new output and verify source evidence. Do not treat example answers or the
existence of this file as proof of skill activation. Keep user-specific local paths
out of the reusable rules.
