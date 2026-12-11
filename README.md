# Citizen development examples

Bring a small permitted task of your own, or start with the [supplier quote comparison brief](exercises/supplier-quotes/BRIEF.md). The shared exercise asks you to help a buyer using two fictional offers: a [text quote](exercises/supplier-quotes/northmere-quote.txt) and an [Excel workbook](exercises/supplier-quotes/rillstone-quote.xlsx). Choose what to compare and how to present the evidence.

## Start here

1. [Download the repository ZIP](https://github.com/AIROtec/citizen-development-examples/archive/refs/heads/main.zip), extract it and open the folder containing this README in your approved workspace.
2. Read the [data and connections guide](exercises/data-and-connections.md). Use fictional or explicitly permitted information. Start in Interactive mode with Ask every time.
3. Describe your goal in your own words. Work through **Understand → Design → Build → Test and improve → Make reusable** at a depth that suits your task. Keep source files intact and save your work separately.
4. At each [phase handoff](exercises/phase-handoffs.md), save a short note linking the relevant files, decisions and checks. In a new chat, ask the agent to read that note.

## When you want worked help

The [worked example](exercises/supplier-quotes/worked-example/README.md) includes separate fictional inputs, normalized JSON and a saved HTML report. Its [reusable skill](skills/supplier-quote-comparison/SKILL.md) lives under `skills/`. The Python tool checks JSON against a bundled schema, returns feedback, calculates comparable delivered costs and generates HTML. It requires Python 3 and [jsonschema>=4.18,<5](skills/supplier-quote-comparison/requirements.txt). Other examples have their own requirements.

Use the [packaging guide](exercises/package-as-skill.md) to save your own method. Facilitators can use the [rehearsal prompts](exercises/supplier-quotes/COPILOT-REHEARSAL.md) to check extraction, error recovery and reuse.

## Earlier optional examples

[Meeting planning](exercises/planning/BRIEF.md), [numbers](exercises/numbers/BRIEF.md), [writing](exercises/writing/BRIEF.md), [maintenance tasks](exercises/records/BRIEF.md) and the [messy-source challenge](exercises/source-to-report/README.md) are available for independent practice. Choose one if it fits your work. Any numbered levels or checkpoints in those examples belong to that example.
