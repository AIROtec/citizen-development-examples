# Optional worked walkthrough

This shows one possible solution. It is not the required participant workflow.

# From a source to a checked report

This continues the fictional sales example. The source is not yet a clean Python
input. Use Copilot to find and inspect it, investigate a questionable value, run
saved Python steps and explain the checked result. Write your own requests.

## The job

Produce a Completed-order report for the current export. Keep the source unchanged.
Save where it came from, what changed, what remains uncertain and how the result
was checked. A successful download is not proof that the data is usable.

1. Read sources/INDEX.md. Locate the export, its format notes and the status update.
2. Inspect the raw file. Identify the delimiter, dates, amount format and statuses.
3. Distinguish a known conversion from an unresolved meaning. What does Closed mean
   for A03? Find evidence before choosing Completed or Cancelled.
4. Inspect the supplied preparation script and explain what it can decide by rule.
   Run it without a decision first: audit.json should explain the blocked row;
   there must be no normalized.csv or final report.
5. Read the status update, decide whether it resolves this row, and save that
   evidence in a decision record. worked-decisions/ contains labeled examples
   if you need to pick up here. They are supplied decisions, not agent discoveries.
6. Rerun preparation with the decision, then run report.py on normalized.csv.
   Check both the source-to-cleaned changes and the calculated output.

## Division of work

| Work | Who does it |
| --- | --- |
| Locate the right export/document; read source notes; investigate Closed | Copilot using available file, browser or connection tools |
| Decide which source and interpretation to use when evidence conflicts or is missing | You, with Copilot explaining the options and consequences |
| Convert documented formats, validate rows and calculate totals | Saved Python code |
| Explain the result, cite the decision and surface remaining questions | Copilot, followed by your source check |

Python can also retrieve a known file or API response when its endpoint, access
and format are established. The division is based on the task, not a rule that
only agents can retrieve or only people can inspect data.

## Run the supplied continuation

From a copy of this folder, use the workshop Python executable (`python` below):

```text
python scripts/prepare_sales.py sources/orders-first.csv outputs/first-attempt
python scripts/prepare_sales.py sources/orders-first.csv outputs/resolved --decisions worked-decisions/first.json
python scripts/report.py outputs/resolved/normalized.csv outputs/report.json --monthly
```

The first command deliberately exits with a blocked status and saves only an audit.
Use a new output directory/file each time. The resolved report is EUR 250, two
Completed orders, January 100 and February 150; A02/EUR 200 is excluded.

For new-input reuse, use orders-next.csv and a new row-specific decision based on
status-update-next.md. Do not reuse the A03 decision for B03. The worked next result
is EUR 300, two orders, January 80 and February 220, excluding B02/EUR 120.

These are local fictional source captures, not a live system connection. See
retrieval.md for the same workflow with internal sources or public downloads.
The code uses only Python's standard library. No connector or package installation
is part of this exercise. Checkpoints are available under
../checkpoints/00-source-to-report/; copying a complete checkpoint requires no earlier work.
