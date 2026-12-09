# Numbers: make a useful sales summary

**Start here:** [sales-first.csv](inputs/sales-first.csv), a small fictional order
export. You do not need your own business problem. Choose one task level; start
with Level 1 if unsure. You do not have to complete every level.

## Level 1 — A clear answer

Create a short summary of how many orders were Completed and their total value
in EUR. Exclude Cancelled orders. Choose a format that makes the answer easy to
understand and check it against the source.

## Level 2 — A useful report

Create a report that shows Completed sales by **order month**, with enough detail
for a colleague to understand what is included and excluded. Choose the layout
and any visual yourself. OrderDate and DeliveryDate mean different things.

## Level 3 — Harder input and failure handling

Create a reporting method that works with another export and makes unusable input
visible instead of producing a misleading result. Extra inputs are
[sales-next.csv](inputs/sales-next.csv) and
[sales-missing-status.csv](inputs/sales-missing-status.csv).

## What makes a good result?

Every level finishes with a skill, including a text-only method. Level 3 adds
harder input handling; reuse is not reserved for this level.

The figures follow the source and agreed rule, exclusions are clear, and unknown
or invalid data is not guessed. Keep the inputs unchanged and save your result
and enough of your method to use it again. [Data definitions](DATA.md) explain
the fields and the supplied script's stricter validation contract.

Use your own words with Copilot and choose how to solve the task. Code, a particular
file format and a formal skill are not required for every level. If you want help,
`fallback/` contains a labeled worked method; choose one saved checkpoint from
the main pack if useful. These are optional help, not a required sequence.
