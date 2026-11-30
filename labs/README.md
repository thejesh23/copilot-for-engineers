# Labs

Seventeen labs, numbered by lesson (02 to 18).

```bash
uv run tools/lab.py status
uv run tools/lab.py start 05
uv run tools/lab.py check 05
```

Each lab folder has:

- `LAB.md`: the brief. `start` copies it to `practice/ledgerly/LAB.md`.
- `start/`: files added to the practice project when the lab starts.
- `setup.py` (Lab 17 only): builds what files alone can't, here a small git
  repository with two branches at `practice/merge-lab`.

`held-out/` has the checks, their hidden test cases, pristine copies of
files the checks compare against, and a reference solution per lab. They are
kept out of `practice/ledgerly` so that a Claude Code session started there
does not read them. Nothing stops you from reading them. It is your lab.

`tests/test_labs.py` proves each check: it must fail on the starting state
and pass once the reference solution is applied.
