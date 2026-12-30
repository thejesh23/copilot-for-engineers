# Video script: Let it run without you

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Let it run without you
bullets:
- Scoped tools, a limit, and a human sign-off.

> Some work does not need you watching. Docstrings on forty functions. A
> nightly report. {Copilot|Co-pilot} can run it unattended. Then every
> decision you would have made at the keyboard, has to be made before it
> starts.

## Scene 2: The command
visual: code
file: lab-12-run.txt
lang: text
focus: 1-3 | 4-5 | 6 | 7-8
code:
```
copilot -p "Add a one-line docstring to every public function
  in waybill/ that has none. Change nothing else. When you are done,
  run uv run pytest -q and show the output. Stop there."
  --no-ask-user
  --allow-tool='write, shell(uv:*)'
  --deny-tool='shell(git push)'
  --max-ai-credits=30
  --share=overnight-run.md
```

> One command. {-p|Dash p} takes the prompt. The whole task. The check to run.
> And where to stop.

> {--no-ask-user|No ask user}. It may not pause with a question. Then the tools. File
> edits, and the {uv|U V} command. Nothing else. With nobody to ask, a
> request that no rule allows is denied.

> It can never push.

> A spending limit. And a transcript, for the morning.

## Scene 3: Denied
visual: terminal
file: recordings/lab12-unattended.txt
focus: 1-3 | 4
code:
```
● bash(python - <<'PY'
import ast
from pathlib import Path …
  └ ✗ Permission denied because no interactive user response was available. Retry in an …
```

> The real run. Early on, it reaches for Python, to list the functions.

> Permission denied. No interactive user response was available. Only
> {uv|U V} was allowed. That is the harness, doing what the flags said. The
> model has to find another way.

## Scene 4: Done
visual: terminal
file: recordings/lab12-unattended.txt
focus: 1-2 | 3-4 | 5-7
code:
```
● apply_patch(waybill/parcel.py, waybill/label.py, waybill/zones.py, …
  └ Modified 5 file(s): waybill/parcel.py, waybill/label.py, waybill/zones.py, …
● bash(uv run pytest -q)
  └ ..........................................                               [100%] …
● Added one-line docstrings to the six public functions in `waybill/` that lacked them. …
  ..........................................                               [100%]
  42 passed in 0.03s
```

> It does. Five files changed.

> It runs the test command it was given.

> And it stops, with the output. Six docstrings. Forty-two passed. About a
> quarter of a credit.

## Scene 5: A run that could not prove it
visual: terminal
file: recordings/lab17-fix-the-cause.txt
focus: 1-2 | 3-5
code:
```
● bash(pytest -q)
  └ ✗ Permission denied because no interactive user response was available. Retry in an …
  I couldn’t show the suite passing: both `python -m pytest -q` and `pytest -q` were
  blocked before execution because interactive permission wasn’t available. `git diff
  --check` passed.
```

> Another unattended run, from a later lab. It wanted to run the tests. It
> typed {pytest|pie test}, on its own. Not the allowed command. Denied.

> And its report says so. I couldn't show the suite passing. The fix was
> right. The scoping worked. The prompt was missing one fact. The exact test
> command. Put it in the prompt.

## Scene 6: The morning
visual: slide
layout: steps
title: The morning sign-off
bullets:
- Read the end of the transcript
- git diff: the files you expected?
- Run the check yourself

> An unattended run ends with a person. Read the end of the transcript.
> What it did, and what it could not do.

> Then the diff. Are these the files you expected?

> Then run the check yourself. Only then commit.

## Scene 7: Your turn
visual: slide
title: Your turn: Lab 12
bullets:
- Write the command
- The check reads it like a shell would
- Run it, if you like. Then sign it off

> Your turn. Write the command. The check parses it, the way a shell would,
> and tells you what is missing.

> Run it, if you like. The recorded run cost about a quarter of a credit.

> Then sign it off, in the morning's order. Next, input you cannot trust.
