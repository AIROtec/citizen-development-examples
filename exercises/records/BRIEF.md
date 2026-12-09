# Check a maintenance task list

A maintenance task list says what work needs doing, who will do it and when.
For example: inspect a ventilation filter, check a fan belt or clean an air intake.

Use `inputs/records-first.csv`. Each row is one fictional maintenance task.
The Task column names the work. Owner is the person responsible; DueDate is the
date it should be finished. Open means unfinished; Closed means finished.
RecordID is the task's unique reference, such as R02.

Copilot can locate the export, explain Python's findings and investigate a missing
value in supporting records. Keep a value unresolved unless the source establishes
it. Python applies the explicit checks below; it does not choose an owner or invent a date.

## What to produce

Create a short list of tasks with missing details or invalid values. Include the
task reference, task name and the problem so someone can follow it up.

Two examples from the first file:
- **R02 — Check fan belt:** nobody is named as responsible.
- **R03 — Clean air intake:** the due date is missing.

Do not fill in missing names or dates by guessing. Check each finding against
the source, and check that a complete task is not incorrectly flagged.

## Rules for the check

Required columns: RecordID, Task, Owner, DueDate, Status and Priority. RecordID must
be nonempty and unique. A missing required column, repeated column name or
duplicate/empty ID stops the checker because the file structure cannot be trusted.
An empty file or a header with no task rows also stops the checker.

For individual tasks, report a missing Task name, missing Owner, missing DueDate, invalid date,
Status other than Open/Closed or Priority other than High/Normal. DueDate must be
a real date in YYYY-MM-DD form. A blank task name, owner or date is a finding to report,
not a reason to abandon the entire file.

## Add one improvement

Find unfinished tasks due **before 10 March 2026**, the fixed date for this
fictional exercise. These are overdue. Finished tasks and tasks due on 10 March
are not overdue. A missing or invalid date cannot establish whether a task is overdue.

Check both the earlier findings and the new overdue finding. Rerun on
`inputs/records-next.csv` using your saved rules and code.
Use `records-missing-column.csv` for the structural failure example.

If blocked, copy and inspect `fallback/`; its prepared checker includes an
optional overdue setting. Continue from it and record which parts you changed.
