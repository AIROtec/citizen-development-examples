# Fictional export description

This export uses semicolons as separators, dates in DD/MM/YYYY, and a comma as the
decimal separator. NetEUR contains non-negative net amounts in EUR, with two
decimal places. One row is one order; Order is its unique identifier.

| Export column | Report column |
| --- | --- |
| Order | OrderID |
| Ordered | OrderDate |
| Delivered | DeliveryDate |
| State | Status |
| NetEUR | AmountEUR |

DONE means Completed. VOID means Cancelled. Closed alone is ambiguous: an order
may be closed after completion or cancellation. Do not derive its meaning from
the amount, delivery date or neighboring row. Find row-specific evidence or ask
for a decision. If it remains unresolved, stop the final report.
