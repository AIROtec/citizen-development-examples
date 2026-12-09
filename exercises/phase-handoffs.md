# One Markdown entry point for each phase

Keep the same problem throughout. Every phase has a Markdown document that gives
the next chat a clear starting point. It may contain the whole spec, design or
analysis. When the work includes scripts, Excel workbooks, example data or other
files, the Markdown document acts as their index.

Keep the actual working files in their useful formats. The Markdown file explains
their purpose, links the current versions and records decisions, actual status,
checks and the next action. Do not copy a workbook or script into Markdown just
to make it the only file. Keep the entry point concise and useful.

| Phase | Markdown entry point | Contents or linked artifacts |
| --- | --- | --- |
| 1. Understand | Problem spec, e.g. `spec.md` | Goal, user, constraints, success criteria, facts, assumptions and relevant examples |
| 2. Design | Design, e.g. `design.md` | Chosen approach and why, scope and planned checks; links to sketches, workbook layouts or sample input/output where useful |
| 3. Build | Build description or index, e.g. `build.md` | What exists, how to use it and actual run status; links to scripts, workbooks, documents, inputs or outputs |
| 4. Test and improve | Analysis, e.g. `analysis.md` | Expected versus actual results, evidence, changes/rechecks and checks not run; links to improved files, logs or checked examples |
| 5. Package as a skill | `SKILL.md` | Use/check instructions, limits, owner and links to the phase documents, scripts, templates, examples and evidence inside one skill folder |

The filenames are examples; the Markdown entry point is the common practice.
Use the [entry-point template](phase-note-template.md) if helpful, or write your
own spec, design or analysis. Preserve earlier phase documents and update
affected decisions when you return to them.

Start the opening interview in chat only. After files are introduced, save and
review the problem spec in Markdown before Design. At each phase boundary:

1. Save the actual work and update its Markdown entry point. Use relative links
   to current files and explain which ones the next phase needs.
2. Read the Markdown and inspect relevant artifacts. Correct omissions; separate
   facts, assumptions, observed checks and checks not run. Verify links resolve
   to the intended files. Preserve sources and earlier useful versions.
3. Start a **new chat**. Read the Markdown entry point first, then follow only
   the links relevant to the next task. Keep normal permissions and project
   guidance. Do not paste the whole transcript or load every older file.
4. Ask it to restate the goal, constraints, actual checked state and next action.
   Inspect actual file use. If something is missing, fix the entry point or ask
   the person before proceeding.

For example, `design.md` can contain the whole agenda design. Later, `build.md`
can index an Excel agenda or a JSON agenda with a Python checker. `analysis.md`
records actual findings and links the checked version and evidence. These are
format choices, not a prescribed implementation pipeline. The supplied worked
case uses JSON and Python; Excel is an alternative, not a supplied or verified
fixture. A filename or link alone does not establish that the agent read the
relevant sheets, formulas, data or code.

An adaptable restart request:

> Read [Markdown entry point] for the [next phase], then follow the links needed
> for that task. State the goal, constraints, what has actually been checked and
> the next action. Identify missing information before continuing.

A fresh chat avoids relying on the previous conversation, but app or project
instructions and other configured context may still apply. It is not a guarantee
of entirely empty context or correct output. Inspect what was actually read.

Keep choosing your own difficulty. If work is unfinished, capture that status
and the next action in the Markdown entry point. Do not invent completed work
to fill a section. Extra challenge levels remain optional. The final step is to [package the method as a skill](package-as-skill.md) and check it on a new case in a fresh chat.
Prepared examples are help, not evidence that your own work or a fresh-chat
handoff succeeded. These handoffs remain to be rehearsed live.
