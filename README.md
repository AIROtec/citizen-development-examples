# Citizen development examples

Fictional practice files from AIROtec for learning to build, check and reuse small
AI-assisted workflows. Use GitHub Copilot or another agent with local file tools.
All people, orders, meetings and maintenance tasks in these examples are fictional.

## Start here

1. [Download the files](https://github.com/AIROtec/citizen-development-examples/archive/refs/heads/main.zip),
   extract the ZIP, and open the extracted folder in your agent application.
2. In Copilot, start with **Interactive** session mode and **Ask every time** tool
   permissions. Sandboxing is a separate access boundary; keep it in effect.
3. Open [sales-first.csv](exercises/numbers/inputs/sales-first.csv). Ask the agent,
   in your own words, to describe the file. Find a cancelled order and verify its
   ID and amount directly in the source.
4. Choose a route below. Keep original inputs unchanged and put your own work in
   a separate `work/` folder. Save your actual run steps and checks using the
   [reuse note](exercises/reuse-note-template.md).

## Choose a route

| Route | What you practise |
| --- | --- |
| [Source to report](exercises/source-to-report/README.md) | Locate sources, investigate ambiguous meaning, prepare data and explain a checked report |
| [Numbers](exercises/numbers/BRIEF.md) | Completed-order totals, monthly reporting, validation and new-input reuse |
| [Writing](exercises/writing/BRIEF.md) | Agreed actions, source references and honest unknowns |
| [Maintenance tasks](exercises/records/BRIEF.md) | Missing fields, invalid values and overdue checks |
| [Demonstrations](exercises/demonstrations/README.md) | Compare exports and process a batch with explicit failures |

[Worked checkpoints](exercises/checkpoints/README.md) let you resume partway
through. Copy a whole checkpoint folder. These include prepared answers, review
notes and optional skill examples; they are not evidence of your own execution
or unseen assessments. Try the original brief first for an unaided attempt.

## Python

The supplied scripts use only Python's standard library. They were checked on
Python **3.15.3** on 9 December 2026. Verify your actual interpreter before running
them; use its full path if `python` is unavailable or points to a different runtime.
The writing route does not require Python. No extra Python packages are needed.

Read each example's instructions for its command and input contract. Scripts
preserve original inputs and refuse to overwrite existing output. Use a new
output path when rerunning. Fixed maintenance examples use 10 March 2026 as their
fictional review date, not today's date.

Local script checks do not prove that an agent read the intended file, used the
saved code, loaded a skill or produced a correct result in your environment.
Inspect the actual output and check it against the source after each run.
