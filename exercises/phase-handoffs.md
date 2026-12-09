# Save the work, start a fresh chat

Keep the same problem throughout. Preserve the useful work from each phase in
the format that suits it: a document, sketch, script, Excel workbook, example
data, test output or reusable template. There is no required file extension or
separate Markdown document for every phase. Give files clear names.

The actual working files are the handoff. Add a short note only for context the
files do not contain, such as a decision, untested assumption or next action.
That context can also live in a workbook's instructions sheet or a document's
existing notes. Avoid duplicating information just to fill a template.

| Phase | Save | Include |
| --- | --- | --- |
| 1. Understand | Problem brief, requirements document or annotated example | Goal, user, constraints, success criteria, confirmed facts and open assumptions |
| 2. Design | Sketch, outline, workbook layout or sample input/output | Chosen approach and why, scope, relevant inputs/output and planned checks |
| 3. Build | Actual script, Excel workbook, document, example data or other output | Working files and inputs; actual run status and unfinished work where not evident |
| 4. Test and improve | Improved files plus test results, logs, checked examples or validation sheet | Expected versus actual results, evidence, changes/rechecks and checks not run |
| 5. Make reusable | Reusable script, workbook, template or optional skill, with use instructions | Required files, use/check steps, limits, owner and when human review is needed |

Start the opening interview in chat only. Once files have been introduced, save
and review the problem brief before Design. At each later phase boundary:

1. Save or update the actual working artifacts. Add only missing handoff context.
2. Inspect them yourself. Correct omissions and separate facts, assumptions,
   observed checks and checks not run. Preserve sources and working files.
3. Start a **new chat**, then explicitly ask it to read the next phase's relevant
   files. Keep normal permissions and project guidance. Do not paste the whole transcript.
4. Ask it to restate the goal, constraints and next action before proceeding.
   Confirm it used the right files; if something is missing, clarify or fix the handoff.

Suggested loading: Design reads the brief and relevant examples; Build reads
the chosen design and selected inputs; Test reads the success criteria and
actual work/input; Reuse reads the checked working files and test evidence. The reuse
instructions should identify what a later run needs. Load only relevant material;
do not automatically load every saved artifact or all older versions.

For example, the shared meeting case could produce a brief, an agenda outline,
an Excel agenda or a JSON agenda with a Python checker, check results, and a
reusable agenda template. These are format choices, not a prescribed pipeline.
The supplied worked case uses JSON and Python; an Excel workbook is an alternative,
not an included or verified fixture. Verify that the agent actually reads the
relevant sheets, formulas, data or code; seeing a filename is not reading its contents.

An adaptable restart request:

> Read [relevant file paths] for the [next phase]. State the goal, constraints,
> what has actually been checked, and the next action. Identify missing information
> before continuing. Use the saved files rather than assuming an earlier conversation.

A fresh chat removes reliance on the previous conversation, but app or project
instructions and other configured context may still apply. It is not a guarantee
of an entirely empty context or of correct output. Inspect what was actually read.

Keep choosing your own difficulty. If work is unfinished, save that status and
the next action; do not invent a completed result to fill an artifact. Returning
to an earlier phase means updating its artifact and any affected later decisions.
Formal skills and extra challenge levels remain optional.

Prepared examples in this pack are help, not your personal handoff record. No
live fresh-chat handoff has been verified by supplying this guide.
