# Normalized purchasing case

Use JSON objects with named fields. All listed fields are required unless marked optional. The tool handles a single shipment, EUR before VAT, whole-piece demand and a common delivery deadline. Confirm these terms from the source. For an unsupported term, ask for clarification before running.

- Root: `requirements` maps stock codes to positive integer quantities. `deadline_days` is a positive integer in working days. `quotes` is a nonempty array.
- Quote: `supplier` identifies the offer uniquely (include quote ID for multiple offers from one supplier), `currency` is EUR, `tax_basis` is ex_vat, `days` is the promised working-day lead time, `terms_source` identifies the location of the shipment, freight and delivery terms. `freight` is the EUR charge once per shipment, including an explicit zero for included freight. Optional `free_from` waives freight when the goods subtotal reaches that amount.
- Quote `items` maps the exact required stock codes to objects. Each has `pack` (whole pieces per order increment), `basis` (piece, pack or kg), `rate` (EUR per pricing unit) and `source` (source file and paragraph or sheet/cells). For kg pricing include positive `kg_each` from the source. For pack pricing the price applies to one whole order pack.
- Currency amounts and weights accept decimal numbers or decimal strings. Round each extended line and freight to cents, half up. Cheapest on-time offers share first place on a tie. Late offers remain visible.

The executable contract is [quote-case.schema.json](quote-case.schema.json). Python also checks cross-document rules such as matching stock codes.
