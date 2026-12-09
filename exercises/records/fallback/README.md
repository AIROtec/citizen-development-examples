# Prepared maintenance-task checker — not learner-created work

The checker reports missing fields and invalid values, while malformed structure
stops execution. Inspect it with Copilot before use. Arguments are input CSV and a
new output JSON path; optional `--overdue` adds the fixed 10 March 2026 rule.

First-file findings: R02 (Check fan belt) has no responsible person; R03 (Clean air intake) has no due date; R06 (Check mounting bolts) has an invalid status.
Continue by enabling and checking overdue behavior. Preserve these earlier findings
and inspect the new result. Use records-next.csv for fresh-input reuse. Save the
actual Python executable and invocation in your reuse note.

Task is a required column. A missing Task column, repeated column name or input
with no task rows stops without a findings file. A blank Task name within a row is
reported as missing Task; the checker continues checking the remaining tasks.
