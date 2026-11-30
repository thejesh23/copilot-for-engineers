# Let the manifest command print a currency symbol other than $

## What is wanted

Depots outside the US print the manifest summary with `$` in front of every amount. `render_summary` in `waybill/label.py` already takes a `currency` option. The command line has no way to pass it.

## What done looks like

- [ ] `waybill manifest FILE --currency "€"` prints every amount in the summary with `€`.
- [ ] Without `--currency` the output is exactly what it is today.
- [ ] A test in `tests/test_cli.py` runs the command on `data/sample-manifest.csv` with `--currency` and checks the total line.
- [ ] `uv run pytest -q` passes.

## Where to look

`waybill/cli.py`: `build_parser` and `main`.

## Out of scope

- Do not change `waybill/label.py`. The summary's layout is pinned by tests.
- No currency conversion. This is the symbol only.
- The `quote` command.
