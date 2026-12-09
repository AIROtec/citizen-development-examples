# Maintenance Tasks — 07-saved-skill

Inspect an optional skill package and test the working method it contains.

This is a prepared checkpoint. Copy this whole folder to your own workspace;
it contains its input, method/code, saved output and checks. No earlier checkpoint
is needed. Inspect BRIEF.md and outputs/result.md. Write your own requests and
record what you changed. The scripts are supplied fallback code, not learner-created code.

## Resume here

Open a terminal in your copied checkpoint folder. Use the Python executable available in your workshop environment; `python` below stands for that executable.

```text
python scripts/check_records.py inputs/records-next.csv outputs/my-result.json --overdue
```

Use a new output name for every run. Existing outputs are protected. A failed rerun can leave an older output visible; check the input identity and the execution result.

Then use CHECKS.md to compare with the source. Save your actual execution steps.
The saved Markdown report is a readable worked rendering; a Python rerun creates JSON. You may ask Copilot to make a readable report and check that it preserves the facts.

## Continue

Read skill-example/README.md for optional prepared help. The workshop ends by packaging your own checked method as a skill and testing a new case.

Local script execution was checked on Python 3.15.3; writing
examples were source-reviewed in the authoring session. These are not recordings
of Copilot behavior, actual delegated reviews or skill activation.
