# Finish with one reusable skill

The final workshop outcome is a skill containing everything needed to repeat
your checked method. Keep the same problem and the artifacts developed through
Understand, Design, Build, and Test and improve. Package those into the skill
instead of starting a different example at the end.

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
.github/skills/my-working-method/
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

Preserve everything needed for reuse, including decisions and limits. Keep
unused drafts out of the active file index and label retained history. A new
test input and its expected answer belong to the test, not to the skill's
instructions. A ZIP can transport the package; a ZIP alone is not a loaded skill.

## Final fresh-chat check

Review the complete folder and its links. In a fresh local session, verify that
the skill is available and actually loaded. Give it a new case of the same
problem and inspect the files it reads, any script it runs, and the actual result.
Check that result against the new input and success criteria. An explicit read
of `SKILL.md` is instruction loading; label it honestly if automatic skill
discovery has not been observed.

Record these separately in the analysis or reuse guide:

- **Packaged:** required files are present and links resolve.
- **Loaded:** observed the skill instructions and relevant files being used.
- **Checked on a new case:** actual execution/output was inspected against that case.
- **Remaining:** unrun checks, limitations, owner and next action.

The shared meeting case uses a new meeting brief for this final check. For your
own problem, choose an equivalent new input. The intended endpoint is a packaged
and checked skill. If time or tools prevent completion, save the partial package
and state exactly what remains; do not mark loading or testing complete by inference.

This guide is preparation material. It does not create, install or verify your
skill. Final packaging, discovery/loading, new-case execution and workshop timing
remain to be rehearsed live.

Structure checked against [GitHub's agent skill documentation](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)
on 9 December 2026. Verify behavior in the installed local app during rehearsal.
