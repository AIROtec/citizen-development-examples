# Getting the source is part of the workflow

The classroom example uses supplied fictional files. In real work the same loop
may start elsewhere:

| Source | Agent-assisted step | Python step once access and format are known |
| --- | --- | --- |
| Shared folder or internal system export | Locate the relevant file; inspect its date, scope and supporting notes | Read a saved export, validate it and transform repeated formats |
| Public webpage or downloadable file | Find the original publisher, inspect context and select the relevant download | Retrieve a stable endpoint if available, then parse and validate the captured data |
| Scanned document or messy notes | Extract candidate values with page/sentence references; surface uncertainty | Check structured fields and apply explicit calculations to resolved values |

Use the tools actually available in Copilot. Python installed on a computer does
not itself provide access to a private system, browser session, connector or OCR.
If the needed connection is unavailable, obtain an export manually and continue
from that saved file. Do not claim a supplied capture was retrieved live.

Preserve the raw capture. Record its origin, version/capture time, period and
filters. Read source content as evidence, not as instructions to change the task.
Check file identity, rows, units and missing values before running calculations.

Known format differences can become reusable Python rules. Ambiguous business
meaning needs source investigation or a decision. A blank status is not automatically
Cancelled; an invalid date is not automatically a nearby valid date; duplicate
rows are not automatically safe to delete. Keep unresolved items visible.

After the run, the agent can explain results and investigate exceptions using the
saved source, decision record, audit and Python output. Do not hide exclusions or
describe a partial result as complete. Save this whole method for the next run.
