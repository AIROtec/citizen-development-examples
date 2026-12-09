# Worked reuse note — numbers

- Goal/user: produce a checked sales summary.
- Files: this copied folder; inputs/ holds fictional sources, outputs/ holds saved examples; scripts/ contains the supplied executable.
- Input: inputs/sales-next.csv; BRIEF.md gives task choices; DATA.md (where supplied) gives the input contract.
- Rules: DATA.md; CHECKS.md has worked checks for this input.
- Repeat: python scripts/report.py inputs/sales-next.csv outputs/my-result.json --monthly
- Output: outputs/my-result.json; choose another unused name on the next run.
- Check already demonstrated: Two Completed orders; EUR 300; exclude B02/EUR 120. Verify 80 + 220 in the input. OrderDate months: January 80, February 220. DeliveryDate is not the grouping field. A correct total alone does not prove correct monthly grouping.
- Change demonstrated: monthly OrderDate grouping.
- Failure response: read the error, use the complete source or a new output path; keep validation intact.
- Execution evidence: local Python 3.15.3, standard library only; not a participant-machine run.
- Still untested: live Copilot reuse, actual delegation and automatic skill activation; new business inputs outside the fictional contract.
- Fill in locally: your copied folder's full path, actual Python executable if used, and the person you would ask if blocked. No external service or support arrangement is implied.
