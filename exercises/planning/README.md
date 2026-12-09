# Shared planning example — optional worked help

Use [the brief](BRIEF.md) or keep working on your own problem. The facilitator
uses this one meeting-planning problem throughout; these saved examples are
prepared teaching aids, not an observed Copilot run or a required pipeline.

The opening is chat only. After files are explained:

Save your own phase artifacts using the [handoff guide](../phase-handoffs.md).
Keep a Markdown entry point for each phase: the whole result or an index to
other files. Review it, then read it first in the next fresh chat and follow
only relevant links. These worked fixtures supplement your record; they do not replace it.

Prepared files available:

- `inputs/brief-first.json` records the 30-minute, six-person meeting requirements.
- `worked/agenda-first.json` is a prepared 30-minute agenda.
- `worked/agenda-overlap.json` is a deliberately flawed agenda: 35 scheduled
  minutes, with a five-minute overlap. `worked/agenda-missing-time.json` has an
  unknown end time; investigate rather than guessing it.
- `worked/agenda-buffer.json` adds a three-minute buffer while preserving 30 minutes.
- `worked/agenda-appended-buffer.json` is the prepared mistake: adding the buffer
  without reallocating time produces 33 minutes and fails the agreed limit.
- `inputs/brief-next.json` and `worked/agenda-next.json` demonstrate the same
  method for a 20-minute meeting. New input needs a new check.
- `scripts/check_agenda.py` checks fixed time and required-topic rules. It does
  not judge the quality of the proposed discussion or people's actual commitments.

From this folder, use a verified Python executable in place of `python`:

```text
python scripts/check_agenda.py --brief inputs/brief-first.json --agenda worked/agenda-first.json
```

The checker only reads inputs and prints JSON. Exit 0 means the fixed checks
passed, 1 means a rule failed, and 2 means the input could not be checked. It
requires integer minute offsets, unique topic IDs and nonempty topic titles.
Every minute from zero to the meeting limit must be covered once; all required
topic IDs must appear. These rules were chosen for this exercise, not every meeting.

For comparison, match first/buffer agenda items by `id`, not row position. Discuss
whether the changed allocations serve the goal. For a batch demonstration, check
first and buffer against brief-first, then missing-time against the same brief;
keep all three outcomes visible. Do not call two passes a complete batch success.

For a reuse demonstration, save the brief, your planning instructions, relevant
checks, limitations and the actual way to run them. Then [package the method
as a skill](../package-as-skill.md), including those documents, the checker if
used, templates and examples. Test actual loading and a new case in a fresh chat. Record who reviews the plan before anyone acts on it.
Do not treat these worked files as evidence of live model performance or learning.
