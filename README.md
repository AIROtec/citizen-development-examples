# Citizen development examples

Fictional practice files from AIROtec for learning to build, check and reuse small
AI-assisted workflows. Use GitHub Copilot or another agent with local file tools.
All people, orders, meetings and maintenance tasks in these examples are fictional.

## Start here

Before sending anything, read [data and connections](exercises/data-and-connections.md).
Cloud-model requests send included content to the AI service/provider for processing.
Use the approved account/model and fictional or explicitly permitted data; confirm
company rules for data, external access and sharing. No live corporate connection
is needed. Dependencies and data destinations belong in the design.

1. [Download the files](https://github.com/AIROtec/citizen-development-examples/archive/refs/heads/main.zip),
   extract the ZIP, and open the extracted folder in your agent application.
2. In Copilot, start with **Interactive** session mode and **Ask every time** tool
   permissions. Sandboxing is a separate access boundary; keep it in effect.
3. Choose your own small problem or the shared meeting-planning brief below.
   Begin in chat, then use files when useful. Choose your depth; no need to finish all levels.
4. Read the brief, describe the result you want in your own words, and choose your
   approach with the agent. Keep originals unchanged; save your own work in `work/`.

## Keep one problem throughout

Use your own small problem or the shared [meeting-planning brief](exercises/planning/BRIEF.md).
Start in chat; files come later. The same 30-minute handover meeting carries the
worked planning examples, fixed-rule checks, improvements, review and reuse.
[Optional planning help](exercises/planning/README.md) includes checked fixtures
and a small Python checker. It does not establish a successful live agent run.

## Save an artifact, start a fresh chat

Each phase keeps its actual useful artifacts: a brief, design sketch, script,
Excel workbook, document, example data, checked output or reusable template.
Every phase has a Markdown entry point: the whole spec/design/analysis or an
index linking the other artifacts, decisions, status, checks and next action. Follow the [phase handoffs](exercises/phase-handoffs.md).
Review that Markdown file and its artifacts. In a fresh conversation in the same
working folder/current checkout, verify the files are present and read it first,
then follow only the links needed for the next phase. The [small note template](exercises/phase-note-template.md) is optional help.
Start the opening in chat; save the first brief after files have been introduced.
Keep assumptions and unfinished work visible. Do not copy the whole transcript.
Project instructions and memory may remain; select relevant context deliberately.
Markdown is our default for text documents; JSON holds structured data.

## Final outcome: a reusable skill

[Package your checked method as a skill](exercises/package-as-skill.md), with
SKILL.md linking the phase documents and all needed scripts, templates, examples
and check evidence inside one folder. Every difficulty level finishes with a skill;
text-only is valid. Separate reusable rules, variable inputs and original examples.
Load it in a fresh conversation in the same workspace and test a new case, then
a request missing essential information. Expect clarification before action.
Skills do not install tools, runtimes or permissions. Record packaged, loaded,
new-case and missing-input checks separately; do not claim unrun tests passed.

## Additional optional tasks

The learning steps are **Understand → Design → Build → Test and improve → Make
reusable**. Clarify your goal and success criteria, compare approaches, build a
small version, check it and save the working method with its limits. Return to
earlier steps when needed; the three task levels offer depth, not a requirement
to finish every step. Your own small problem is welcome.

| Route | Starting input | Level 1 | Level 2 | Level 3 |
| --- | --- | --- | --- | --- |
| [Numbers](exercises/numbers/BRIEF.md) | [Sales CSV](exercises/numbers/inputs/sales-first.csv) | Sales summary | Monthly report | Harder input / failure handling |
| [Writing](exercises/writing/BRIEF.md) | [Meeting notes](exercises/writing/inputs/notes-first.md) | Action list | Meeting handoff | Harder notes / missing information |
| [Maintenance tasks](exercises/records/BRIEF.md) | [Task list](exercises/records/inputs/records-first.csv) | Findings list | Follow-up view | Harder input / failure handling |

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
