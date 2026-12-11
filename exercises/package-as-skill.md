# Finish with one reusable skill

The final workshop outcome is a skill containing everything needed to repeat
your checked method. Keep the same problem and the artifacts developed through
Understand, Design, Build, and Test and improve. Package those into the skill
instead of starting a different example at the end.

A simple text-only method is valid. Choose the resources your task needs.

## Turn the example into a reusable method

Separate these before assembling the folder:

| Role | Supplier comparison example |
| --- | --- |
| Reusable rule | Normalize the offers, validate the JSON, calculate delivered costs and check the result against its source |
| Variable input | Required quantities, quoted units, order increments and freight terms |
| Original example | Keep the original buyer’s brief and quoted values in the example files |
| Missing information | Look for a required conversion factor in the source. If it is absent, ask for clarification |

Keep the phase documents for traceability. Label original-case documents and
superseded decisions as examples/history, rather than permanent instructions.
Link current operational rules, templates and scripts directly from SKILL.md.
The new case supplies its own values; do not silently reuse the original brief.

## What goes into it

`SKILL.md` is the skill's Markdown entry point. It explains when to use the skill,
the inputs it needs, the working method, what to read or run, the checks to make,
and when to ask a person. It links the other files, so they can be read when needed.

Include the phase documents (spec, design, build index and analysis), working
scripts, templates or workbooks, reusable example inputs and actual check
evidence. Include the files your method uses; a writing skill may need no code.
Keep links relative and update them after copying files into the package.

One possible layout, adapted to the work:

```text
skills/my-working-method/
  SKILL.md             Instructions and links to the rest of the package
  references/          Spec, design, build index, analysis, rules and limits
  scripts/             Working code and checks, if used
  assets/              Templates, workbooks, example data and checked examples
```

The supporting folder names are choices. The skill folder and its required
`SKILL.md` follow Copilot's skill structure. `SKILL.md` starts with YAML
frontmatter containing a lowercase, hyphenated `name` and a `description` of
what the skill does and when to use it. Keep Interactive + Ask every time;
packaging a skill does not require broader tool permissions.

YAML frontmatter means the short metadata block between `---` lines at the top
of the file. The facilitator shows its name/description, instructions and file
links before you create the package; you do not need to memorize its syntax.

A skill guides the agent; it does not install runtimes, file tools, dependencies
or permissions. Record what the method needs and what was actually available.
Keep the entry point concise and read supporting files only when relevant.

For the published [supplier skill](../skills/supplier-quote-comparison/SKILL.md), the Python dependency is [jsonschema](../skills/supplier-quote-comparison/requirements.txt). The [worked example](supplier-quotes/worked-example/README.md) keeps the test inputs and saved output outside the reusable skill folder.

Carry forward the [data route and connection dependencies](data-and-connections.md)
from your design. Check the recipient and allowed data before sharing a skill;
exclude credentials and private examples that the recipient may not receive.

Preserve everything needed for reuse, including decisions and limits. Keep
unused drafts out of the active file index and label retained history. A new
test input and its expected answer belong to the test, not to the skill's
instructions. A ZIP can transport the package; a ZIP alone is not a loaded skill.

## Final fresh-chat check

Review the complete folder and its links. Use a fresh local conversation in the
same working folder/current checkout, following the rehearsed app procedure.
Verify the saved files are present and the skill is available and actually loaded.
Give it a new case of the same
problem and inspect the files it reads, any script it runs, and the actual result.
Check that result against the new input and success criteria. An explicit read
of `SKILL.md` is instruction loading; label it honestly if automatic skill
discovery has not been observed.

Define the expected result before running. Also try a separate request missing
one essential input: a kilogram-priced offer without a documented weight per piece should prompt a clarification question before calculating a total. Make sure that value is not supplied elsewhere in
the test context. Inspect the response and any actual files/tool calls. Record
the model/environment, new-case result and missing-input result separately;
neither an agent's success claim nor one passing example proves general reliability.
During facilitator rehearsal, also try an unrelated request to check scope.

Record these separately in the analysis or reuse guide:

- **Packaged:** required files are present and links resolve.
- **Loaded:** observed the skill instructions and relevant files being used.
- **Checked on a new case:** actual execution/output was inspected against that case.
- **Missing-input check:** observed a clarification request, or recorded the failure/unrun check.
- **Remaining:** unrun checks, limitations, owner and next action.

The shared purchasing case uses a new supplier quote for this final check. For your
own problem, choose an equivalent new input. The intended endpoint is a packaged
and checked skill. If time or tools prevent completion, save the partial package
and state exactly what remains; do not mark loading or testing complete by inference.

This guide is preparation material. It does not create, install or verify your
skill. Final packaging, discovery/loading, new-case execution and workshop timing
remain to be rehearsed live.

Structure checked against [GitHub's agent skill documentation](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)
on 9 December 2026. Verify behavior in the installed local app during rehearsal.
