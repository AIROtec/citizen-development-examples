# Worked reuse note — maintenance-tasks

- Goal/user: identify maintenance tasks needing follow-up.
- Files: this copied folder; inputs/ holds fictional sources, outputs/ holds saved examples; scripts/ contains the supplied executable.
- Input: inputs/records-next.csv; BRIEF.md gives task choices; DATA.md (where supplied) gives the input contract.
- Rules: DATA.md; CHECKS.md has worked checks for this input.
- Repeat: python scripts/check_records.py inputs/records-next.csv outputs/my-result.json --overdue
- Output: outputs/my-result.json; choose another unused name on the next run.
- Check already demonstrated: N02 missing Owner; N04 missing DueDate; N05 invalid DueDate (30 February). Add overdue to N02: four issues across three tasks. A missing or invalid date cannot establish overdue status. Due on the review date is not overdue.
- Change demonstrated: fixed-date overdue findings.
- Failure response: read the error, use the complete source or a new output path; keep validation intact.
- Execution evidence: local Python 3.15.3, standard library only; not a participant-machine run.
- Still untested: live Copilot reuse, actual delegation and automatic skill activation; new business inputs outside the fictional contract.
- Fill in locally: your copied folder's full path, actual Python executable if used, and the person you would ask if blocked. No external service or support arrangement is implied.
