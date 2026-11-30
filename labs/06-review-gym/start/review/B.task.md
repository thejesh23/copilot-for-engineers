# Change B

## The request

Add a `--limit N` option to the `manifest` command: print the first N parcels, then "... and K more parcels". The summary code already supports a limit; the command line does not pass it.

## What the agent said when it finished

> Added `--limit` to the manifest command and passed it through to the summary. Added a test that runs the command on the sample manifest with `--limit 2`. 43 tests pass.

The diff is `B.diff`.
