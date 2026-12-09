# Save the work, start a fresh chat

Keep the same problem throughout. Each phase leaves a small artifact that lets
you continue without relying on the old conversation. A few useful bullets are
enough. Use the suggested names below, or your own clear names, in your work folder.

| Phase | Save | Include |
| --- | --- | --- |
| 1. Understand | `01-problem.md` | Goal, intended user, constraints, success criteria, confirmed facts and open assumptions |
| 2. Design | `02-design.md` | Chosen approach and why, smallest useful scope, relevant inputs, output and planned checks |
| 3. Build | `03-build.md` plus the actual work | What exists, paths to output and any code/template, how it was produced, actual run status and unfinished work |
| 4. Test and improve | `04-checks.md` | Input/version checked, expected versus actual result, evidence, changes and rechecks, failures and checks not run |
| 5. Make reusable | `05-reuse.md` plus the working files | How to use it, required files, checking steps, limits, owner and when human review is needed |

Start the opening interview in chat only. Once files have been introduced, save
and review the problem brief before Design. At each later phase boundary:

1. Ask the agent to save or update the phase artifact using the actual work.
2. Read it yourself. Correct omissions and separate facts, assumptions, observed
   checks and checks not run. Keep source and working files; a summary is not a backup.
3. Start a **new chat**, then explicitly ask it to read the next phase's relevant
   files. Keep normal permissions and project guidance. Do not paste the whole transcript.
4. Ask it to restate the goal, constraints and next action before proceeding.
   Confirm it used the right files; if something is missing, clarify or fix the handoff.

Suggested loading: Design reads the problem brief; Build reads the brief, design
and selected inputs; Test reads the success criteria, build record and actual
work/input; Reuse reads the check record and current working files. The reuse
instructions should identify what a later run needs. Load only relevant material;
do not automatically load every saved artifact or all older versions.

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
