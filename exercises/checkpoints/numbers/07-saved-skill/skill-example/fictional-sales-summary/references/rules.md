# Fictional sales input and output rules

One row is one order. Required columns: OrderID, OrderDate, DeliveryDate, Status,
AmountEUR. IDs must be nonempty and unique. Both dates must be real YYYY-MM-DD
dates. Status is Completed or Cancelled; amounts are finite, non-negative net EUR.
Validate every row, including excluded rows, before producing a report. Stop on
missing or invalid required data; do not infer missing values.

Count and sum Completed orders only, and identify excluded Cancelled orders.
Monthly totals use OrderDate, never DeliveryDate. Preserve input and existing
output files. Check one included order, one exclusion, the sum and the grouping.
Reject repeated column names and files with no order rows, including header-only
files. A nonempty input with only Cancelled orders is valid: report zero Completed
orders and EUR 0, with exclusions shown.
