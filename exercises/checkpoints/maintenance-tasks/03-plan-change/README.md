# Maintenance Tasks — 03-plan-change

Start with a working result and a saved plan; implement and check the change.

This is a prepared checkpoint. Copy this whole folder to your own workspace;
it contains its input, method/code, saved output and checks. No earlier checkpoint
is needed. Inspect BRIEF.md and outputs/result.md. Write your own requests and
record what you changed. The scripts are supplied fallback code, not learner-created code.

## Resume here

Open a terminal in your copied checkpoint folder. Use the Python executable available in your workshop environment; `python` below stands for that executable.

```text
python scripts/check_records.py inputs/records-first.csv outputs/my-result.json
```

Use a new output name for every run. Existing outputs are protected. A failed rerun can leave an older output visible; check the input identity and the execution result.

Then use CHECKS.md to compare with the source. Save your actual execution steps.
The saved Markdown report is a readable worked rendering; a Python rerun creates JSON. You may ask Copilot to make a readable report and check that it preserves the facts.

## Continue

Read plan.md and implement the change; keep the original result for comparison.

Local script execution was checked on Python 3.15.3; writing
examples were source-reviewed in the authoring session. These are not recordings
of Copilot behavior, actual delegated reviews or skill activation.
