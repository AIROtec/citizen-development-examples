# Maintenance tasks: find what needs attention

**Start here:** [records-first.csv](inputs/records-first.csv), a fictional
maintenance task list. You do not need your own problem. Choose one task level;
start with Level 1 if unsure. You do not have to complete every level.

## Level 1 — A clear findings list

Identify tasks with missing or invalid details. Make the task and the problem
clear enough that a colleague can follow up. Do not fill gaps by guessing.

## Level 2 — A useful follow-up view

Create a view that helps a coordinator decide what to follow up, including overdue
work and the supplied priorities. Use the fictional review date **10 March 2026**.
Explain what is overdue and what cannot be judged from the available information.
Choose how to present the findings.

## Level 3 — Harder input and failure handling

Create a reusable check for another task list. It should distinguish an issue in
one task from a file it cannot reliably check. Extra inputs are
[records-next.csv](inputs/records-next.csv) and
[records-missing-column.csv](inputs/records-missing-column.csv).

## What makes a good result?

Every level finishes with a skill, including a text-only method. Level 3 adds
harder input handling; reuse is not reserved for this level.

Findings are supported by the source, complete tasks are not incorrectly flagged,
and missing names or dates remain unknown. [Data definitions](DATA.md) explain
the fields, overdue rule and supplied checker contract. Save your result and
enough of your method to use it again; keep original inputs unchanged.

Use your own requests and approach. `fallback/` contains an optional prepared
checker if you want help. Worked checkpoints and skill examples are optional
support, not a required pipeline.
