# Numbers: a checked sales report

To start before the clean file exists, use the separate source-to-report exercise in the main pack. Copilot
locates the fictional export and investigates an ambiguous status; Python applies
documented conversions and calculates this same result. Use the clean input below
as a continuation point if you need to start at reporting.

All orders are fictional. Use `inputs/sales-first.csv`. One row is one order;
amounts are non-negative net EUR. OrderDate and DeliveryDate have different meanings.

Create a separate report of Completed order count and amount. Exclude Cancelled
orders and make exclusions clear. Check one included row, the total and the rule.
Required columns: OrderID, OrderDate, DeliveryDate, Status, AmountEUR. IDs must be
unique/nonempty; dates valid YYYY-MM-DD; Status Completed or Cancelled; amounts
finite and non-negative. Validate every row before filtering. Missing/invalid
required data must stop report creation; do not infer missing values.
Column names must be unique. An empty file or a header with no order rows stops
report creation. A nonempty file containing only Cancelled orders is valid:
report zero Completed orders and EUR 0, with the exclusions shown.

Plan one improvement: totals by **OrderDate month**. Check the original total
again after the change. Use `inputs/sales-next.csv` in a fresh local session to
test reuse. Keep the saved code for unchanged rules. A facilitator may provide a separate unseen input for a final skill demonstration.

Use `sales-missing-status.csv` to explore a failure and recovery. Obtain the correct
source rather than filling the missing column by guessing. If blocked, inspect a
copy of `scripts/` and continue. Its prepared script includes an optional monthly
output setting; enabling and checking that setting is a useful continuation.

Save your result, script, checks and reuse note. Write your own requests; you do
not have to write Python by hand or create an agent skill.
