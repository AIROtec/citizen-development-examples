# Restart either possibility demonstration

Copy this whole folder. It contains both snapshots, all batch inputs, the runnable
demo and its sales-helper dependency. Open outputs/comparison.json or outputs/batch.json.
From this folder run `python demonstrations/demo.py my-new-outputs` with the workshop
Python executable. The output folder must not already exist. Check the newly created files.

Comparison: L01 unchanged; L02 quantity 5 → 7 and delivery 13 → 16 March; L03 absent;
L04 added. A difference needs investigation, not automatic correction.

Batch: EUR 550 from 2 of 3 files; complete is false. The file missing Status failed.
Do not describe this as a complete total. Both operations preserve source files.
The saved outputs were executed locally; no external system is connected.
