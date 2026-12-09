# Fictional maintenance data

Each row is one task. RecordID is its reference; Task names the work; Owner is
the person responsible; DueDate is the intended finish date. Status is Open or
Closed, and Priority is High or Normal. Dates use YYYY-MM-DD. A missing Task,
Owner or DueDate, an invalid date, or an unrecognised Status/Priority is a finding.
Keep missing information unknown.

For Level 2, overdue means Open and due **before 10 March 2026**. Closed tasks and
tasks due on 10 March are not overdue. A missing or invalid date cannot establish
overdue status. Priority is supplied data, not permission to invent a deadline.

## Contract used by the supplied checker

The optional script expects RecordID, Task, Owner, DueDate, Status and Priority.
A missing required column, repeated column name, duplicate/empty ID, empty file
or header with no task rows blocks the whole check. Missing or invalid details
within a structurally valid task are findings; other tasks are still checked.

These rules describe the prepared implementation and help judge a reusable
Level 3 solution. They are not programming instructions for every participant.
