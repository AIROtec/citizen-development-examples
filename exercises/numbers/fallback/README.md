# Prepared continuation — not learner-created work

Copy this folder into your working folder. Ask Copilot to inspect the script and
the input contract, then run it with the Python executable. Arguments
are input CSV and a new output JSON path. Optional `--monthly` adds OrderDate totals.
Do not overwrite a prior result; use a different filename when rerunning.

The prepared first result is 2 Completed orders, EUR 250, excluding A02 EUR 200.
Check it yourself in the source. Continue by enabling monthly output, inspecting
the results, then reusing the script on sales-next.csv. Save your actual execution
steps and environment in your reuse note. The script refuses malformed data and
existing output paths. Correct the input or choose a new output; do not remove checks.

Repeated column names and inputs with no order rows stop without a report. A
nonempty file containing only Cancelled orders correctly reports zero Completed
orders and EUR 0, with the cancelled orders listed as exclusions.
