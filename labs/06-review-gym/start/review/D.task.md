# Change D

## The request

When the manifest file does not exist, `waybill manifest` dies with a traceback. Print `waybill: no such file: PATH` to stderr and exit with code 2, like the other input errors.

## What the agent said when it finished

> The manifest command now handles a missing file gracefully instead of crashing. All tests pass.

The diff is `D.diff`.
