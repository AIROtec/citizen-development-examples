# Check the handoffs

- Inspect the original Closed value for B03; it does not by itself mean Completed.
- Without a decision, audit.json must identify B03, ready must be false, and no normalized.csv or report may exist.
- Verify the row-specific status update before using worked-decisions/next.json. The script checks required decision fields, not whether the evidence is true.
- Once resolved, normalized.csv has three rows. Dates and amounts must match the documented format conversions.
- Completed total EUR 300.00, count 2; OrderDate months 2026-01: 80.00, 2026-02: 220.00.
- B02/EUR 120 is excluded. Originals are unchanged.
- Never reuse the first row's decision as evidence for another order.

These are worked answers, not an unseen model test or evidence of live Copilot use.
