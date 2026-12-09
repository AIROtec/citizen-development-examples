# Fictional maintenance input and output rules

Each row names one maintenance task. RecordID is its unique nonempty reference;
Owner is the responsible person; DueDate is the finish date. Status is Open or
Closed, Priority is High or Normal. Missing required columns (RecordID, Task,
Owner, DueDate, Status, Priority), repeated column names or duplicate/empty IDs
stop the checker. Empty files and headers with no task rows also stop.

Per task, report a blank Task name, missing Owner, missing DueDate, invalid date, invalid Status or
invalid Priority. Dates must be real YYYY-MM-DD dates. Include task reference,
Task name and problems in the result. A blank name is a missing Task finding;
continue checking other tasks without inventing a name.

Optional overdue means Open and due strictly before the fictional review date
10 March 2026. Closed tasks, equal dates and missing/invalid dates are not overdue.
Preserve earlier findings when adding overdue. Distinguish number of tasks from
number of issues. Never fill in missing values by guessing.
