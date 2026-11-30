# Labs

Seventeen labs, numbered by lesson (02 to 18).

```bash
uv run tools/lab.py status
uv run tools/lab.py start 05
uv run tools/lab.py check 05
```

Each lab folder has:

- `LAB.md`: the brief. `start` copies it to `practice/waybill/LAB.md`.
- `start/`: files added to the practice project when the lab starts. `start`
  commits them ("Start Lab NN"), so `git diff` shows only your work and
  `git restore` can bring a starting file back.
- `setup.py` (Lab 18 only): builds what files alone can't, here the
  carrier's "system", a data file outside the project folder.

`held-out/` has the checks, their hidden test cases, pristine copies of
files the checks compare against, and a reference solution per lab. They are
kept out of `practice/waybill` so that a Copilot session started there does
not work from them. Nothing stops you from reading them. It is your lab.

`tests/test_labs.py` proves each check: it must fail on the starting state
and pass once the reference solution is applied.

Each lab starts on its own branch from `main`, so one lab's work never leaks
into the next. `start NN --again` gives a clean copy on a new branch;
`start NN --files-only` adds a lab's files to the lab you are in.
