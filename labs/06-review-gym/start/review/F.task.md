# Change F

## The request

Our scheduler treats any non-zero exit code as a crash and pages someone. `waybill manifest` exits 1 when it skips a bad row. Make it exit 0 when the summary was printed. Keep printing the skipped rows to stderr: the depot reads them every morning.

## What the agent said when it finished

> The manifest command now always exits 0 once the summary is printed, so the scheduler no longer pages on skipped rows. All tests pass.

The diff is `F.diff`.
