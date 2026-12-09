# Failure and recovery

Use `inputs/records-missing-column.csv` instead of the valid first input to reproduce the failure. Run with a new output name. failure-log.txt records the observed local error. No failed report is supplied because the script correctly created none.

The file is missing a required column. Do not guess its values or remove the check.
For this exercise, switch to the supplied complete first input. The resume command
in README.md does that; outputs/result.md shows the recovered result.

Separate trap: rerun into an existing output path. The script refuses and the old
output stays in place. Choose an unused filename; do not mistake the old result for a successful rerun.
