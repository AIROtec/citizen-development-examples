# Citizen development examples

Fictional practice files from AIROtec for learning to build, check and reuse small
AI-assisted workflows. Use GitHub Copilot or another agent with local file tools.
All people, orders, meetings and maintenance tasks in these examples are fictional.

## Start here

1. [Download the files](https://github.com/AIROtec/citizen-development-examples/archive/refs/heads/main.zip),
   extract the ZIP, and open the extracted folder in your agent application.
2. In Copilot, start with **Interactive** session mode and **Ask every time** tool
   permissions. Sandboxing is a separate access boundary; keep it in effect.
3. **No problem of your own?** Choose a supplied route below and open its starting
   input. Start at Level 1 if unsure. You do not have to finish all levels.
4. Read the brief, describe the result you want in your own words, and choose your
   approach with the agent. Keep originals unchanged; save your own work in `work/`.

## Choose a task

The learning steps are **Understand → Design → Build → Test and improve → Make
reusable**. Clarify your goal and success criteria, compare approaches, build a
small version, check it and save the working method with its limits. Return to
earlier steps when needed; the three task levels offer depth, not a requirement
to finish every step. Your own small problem is welcome.

| Route | Starting input | Level 1 | Level 2 | Level 3 |
| --- | --- | --- | --- | --- |
| [Numbers](exercises/numbers/BRIEF.md) | [Sales CSV](exercises/numbers/inputs/sales-first.csv) | Sales summary | Monthly report | Reusable reporting method |
| [Writing](exercises/writing/BRIEF.md) | [Meeting notes](exercises/writing/inputs/notes-first.md) | Action list | Meeting handoff | Method for different notes |
| [Maintenance tasks](exercises/records/BRIEF.md) | [Task list](exercises/records/inputs/records-first.csv) | Findings list | Follow-up view | Reusable check |

Each brief gives a goal and what makes the result useful. Decide how to solve it;
there is no required tool sequence or pipeline. Writing Level 1 is a simple start
if you prefer text. Check the result against the source, then save enough to use
it again. The [reuse note](exercises/reuse-note-template.md) can help.

For more challenge, try the [messy-source task](exercises/source-to-report/README.md).
For help, choose one [worked example](exercises/checkpoints/README.md) or inspect
a route's fallback. These are prepared answers, not stages you must complete.
Their execution does not prove that your own solution worked. [Comparison and
batch examples](exercises/demonstrations/README.md) are optional demonstrations.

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
