# Two fictional possibilities — demonstration only

**Compare exports:** match orders-before.csv and orders-after.csv by OrderLineID.
L01 is unchanged; L02 changes quantity 5 → 7 and delivery date 13 → 16 March;
L03 is absent from the after file; L04 is newly present. List both source values
and ask which lines need investigation. A difference is not automatically an error.
This is a same-grain snapshot comparison, not an implemented ERP integration.

**Process a folder:** batch-inputs contains two valid sales inputs and one missing
Status. The prepared demo processes valid files and records the invalid file as
failed. EUR 550 is a **partial total from 2 of 3 files**, never a complete result.
Choose the failure policy before running. Keep per-file status and protect inputs.

Run demo.py through the Python executable with a new output directory.
It only reads the supplied copies and writes results; it does not rename files,
connect to services, install tools or schedule work.
