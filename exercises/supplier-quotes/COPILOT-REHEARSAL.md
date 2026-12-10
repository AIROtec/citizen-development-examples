# Copilot rehearsal: supplier quote comparison

Open the repository root in the approved Copilot workspace. Start in Interactive mode with tool permissions set to Ask every time. Paste each block separately. Keep the final quote outside the first chat.

## 1. Compare the two offers

```text
Use the supplier quote comparison skill in this workspace. Explicitly read skills/supplier-quote-comparison/SKILL.md and its linked input reference and schema. Read exercises/supplier-quotes/BRIEF.md, northmere-quote.txt and rillstone-quote.xlsx (all three in the same folder). Inspect the workbook cells. Tell me if any source or tool is unavailable.

Help me decide which offer meets the purchasing brief. Use only these source documents for the quote data. Create a new folder for this run and save the normalized case JSON there. Preserve the originals. Include source locations for prices, units, order increments, weight, lead time and freight. Check the extracted values against the documents. Ask me if essential information is absent.

Use the terminal to run the skill’s Python tool with --check. Show me the command and returned feedback. If a dependency is missing, explain what the approved environment needs. Once validation passes, run the script to create a new HTML report and open it. Show the delivered total before VAT, actual quantities ordered, and delivery time for each supplier. Trace one sheet calculation back to the quoted units and source. Give me the paths to the JSON and HTML and identify any checks you could not run.
```

## 2. Try the feedback loop in the same chat

```text
Make a separate test copy of our JSON and remove the kg_each field from the kilogram-priced sheet line. Run the same validator on that copy and show me its actual feedback before editing anything. Use the cited source to resolve the issue. If there is no documented weight, stop and ask me for it. Otherwise correct the test copy, rerun validation and generate a separately named report. Compare its totals with the first run. Keep both runs available for inspection.
```

## 3. Test reuse in a fresh chat

Start a fresh conversation in the same workspace. Supply the facilitator’s Birch Crossing quote as an attachment or accessible file alongside the purchasing brief. Paste:

```text
Explicitly load skills/supplier-quote-comparison/SKILL.md. Use exercises/supplier-quotes/BRIEF.md and the new Birch Crossing quote I supplied. If you cannot read the new quote, ask me for it. Start from those sources and create new JSON in a separate run folder. Use the existing Python tool to validate it and generate a new HTML report. Verify the ordered quantities, goods subtotal, freight rule and delivered total against the new quote. Show me which skill file you read, what you actually ran, the returned result, and where I can open the report.
```

## Facilitator checks after each run

Keep these checks outside the pasted prompts. Northmere should total €356 and Rillstone €351. The corrected weight should be supported by the workbook at 4 kg per sheet. For Birch Crossing, three sheet bundles and three screw cartons total €306 before VAT, qualifying for waived freight. Record observed tool calls, errors, paths and elapsed time. Mark any skipped step as unrun.
