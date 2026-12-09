# Fictional sales data

One row is one order. OrderID identifies it; OrderDate is the date the order was
placed, and DeliveryDate is the delivery date. AmountEUR is a non-negative net
amount in EUR. Completed orders count toward sales; Cancelled orders do not.
Monthly sales use OrderDate. Do not invent missing information.

## Contract used by the supplied reporting script

The optional worked script expects OrderID, OrderDate, DeliveryDate, Status and
AmountEUR. IDs are nonempty and unique; dates are real YYYY-MM-DD dates; Status
is Completed or Cancelled; amounts are finite and non-negative. Column names are
unique. Missing/invalid required data or no order rows stops report creation.
Every row is checked, including excluded rows. A nonempty input with only
Cancelled orders legitimately has zero Completed orders and zero Completed sales.

These details describe the supplied reusable implementation. They are not a list
of programming steps required for a Level 1 answer. At every level, a result must
not conceal missing evidence or count Cancelled orders as Completed sales.
