# Worked example: supplier quote comparison

Start with the [open-ended purchasing exercise](../BRIEF.md), or inspect this worked example to see how a skill validates normalized quotes and compares delivered costs.

From this directory, run:

```sh
python3 -m pip install -r ../../../skills/supplier-quote-comparison/requirements.txt
python3 ../../../skills/supplier-quote-comparison/scripts/compare.py --check validation/fresh.json
python3 ../../../skills/supplier-quote-comparison/scripts/compare.py validation/fresh.json comparison.html
```

Open `comparison.html` in a browser. The [fictional sources](validation/sources.txt) and [saved report](validation/report.html) show Elm at €64 delivered and Kestrel at €84. To use the method on another purchase, load the [skill instructions](../../../skills/supplier-quote-comparison/SKILL.md) and supply the new brief and quotes.
