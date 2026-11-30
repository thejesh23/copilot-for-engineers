# Pull request #3: Fix inclusive weight-band pricing

Opened by the Copilot cloud agent on 2026-11-30, about ten minutes after
issue #1 was assigned to it. A draft. Three commits, co-authored by Copilot.
Two files changed, 28 lines added, 1 removed. The diff is
`cloud-agent-pr.diff`.

## The description it wrote

> Parcels at a weight-band limit are charged the next band's price, and 30 kg parcels are rejected.
>
> - **Pricing:** Include each band's upper limit; weights above 30 kg remain too heavy.
> - **Regression coverage:** Check band boundaries across all zones and rejection at 30,001 g.
>
> - Fixes #1

## What it said when it finished

> Fixed weight-band selection so exact limits use that band's price. Added
> regression coverage for every band and zone, including the 30 kg limit.
>
> **Tests:** uv run pytest -q — 66 passed in 0.13s
>
> CLI checks confirmed that 2,000 g costs 7.00, 30,000 g is accepted, and
> 30,001 g is rejected. CodeQL found no alerts.

## What the pull request page showed

```
$ gh pr checks 3
no checks reported on the 'copilot/fix-price-band-charging' branch
```

The repository has a CI workflow that runs the tests on every pull request.
