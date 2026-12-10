# Citizen development practice files — all information is fictional

Start the current workshop with the [supplier quote comparison brief](supplier-quotes/BRIEF.md). It links to both supplier documents. Earlier exercise packs below are optional references.

The workshop follows five learning steps: **Understand → Design → Build → Test
and improve → Make reusable**. Clarify your problem, compare approaches, create
a small version, check it and preserve what works. Return to earlier steps when
you learn something new. Choose your depth. Each phase preserves the useful work in its natural format; record unfinished
status honestly. Every phase has a Markdown entry point: the whole spec, design
or analysis, or an index linking the actual working files.

## Continue one problem

Before the first prompt, read [data and connections](data-and-connections.md):
use fictional or explicitly permitted information. Content sent to a cloud model
goes to its service/provider for processing. During Design, record external
dependencies, allowed access and data destinations; no corporate connection is
required for practice.

Start with a small problem of your own, or use the shared [meeting-planning
brief](planning/BRIEF.md). Keep that same problem through the workshop.
Copilot interviews you first; files and optional fixed-rule checks come later.
The shared case is a 30-minute handover meeting for six colleagues.

Choose a depth: a useful first result, one meaningful improvement, or harder inputs
and constraints. Every level finishes with a skill; text-only is valid. You do not
have to complete all three levels. [Prepared planning help](planning/README.md)
is available if needed; it is not a script everyone must follow.

## Save work between phases

Before moving to another phase, follow [Save the work, start a fresh chat](phase-handoffs.md):
keep the actual brief, design, script, Excel workbook, document, checked output
or reusable template, with instructions where needed. Review the Markdown entry point and its relevant artifacts. Start a fresh conversation in the same working folder/current checkout,
read that Markdown file first and follow the links needed for the next phase. The [small note template](phase-note-template.md) is optional help.

## Additional optional resources


These routes are available if you choose them. They are not separate examples
that the facilitator switches to during the five-step story.

| Route | Starting input | Possible result |
| --- | --- | --- |
| [Numbers](numbers/BRIEF.md) | [sales-first.csv](numbers/inputs/sales-first.csv) | A sales summary or report |
| [Writing](writing/BRIEF.md) | [notes-first.md](writing/inputs/notes-first.md) | An action list or meeting handoff |
| [Maintenance tasks](records/BRIEF.md) | [records-first.csv](records/inputs/records-first.csv) | A findings list or reusable check |

The brief gives a goal and what makes the result useful. You choose the requests,
tools, steps and format with Copilot. Keep inputs unchanged, save your own work
separately and check it against the source. Save enough to use the working part
again; [reuse-note-template.md](reuse-note-template.md) is optional help.

## If you want more challenge or help

- [Messy-source challenge](source-to-report/README.md): create a report from an
  export whose format and status meanings need interpretation.
- `fallback/` folders contain labeled prepared methods for the three routes.
- [Worked examples](checkpoints/README.md) contain saved results, code, reviews
  and optional skills. Pick one if useful; their numbering is not your to-do list.
- [Demonstrations](demonstrations/README.md) show export comparison and batch work.

Worked answers are supplied intentionally; try the task first if you want an
unaided attempt. They do not prove that Copilot ran anything on your machine.
Python is available for tasks that benefit from code; the writing route does not
require it. The complete source-to-report workflow is optional. Finish by [packaging your
checked method as a skill](package-as-skill.md), including the Markdown entry
points and all needed working files, then check it on a new case in a fresh chat.
