# Lab 12: Let it run without you

Tonight, with nobody watching, Copilot should add a docstring to every public
function in `waybill/` that has none, run the tests, and stop.

You will not be there to answer a prompt, read a diff as it appears, or say
"not like that". So the decisions you would have made at the keyboard have to
be made now, in the command.

Write the command in `lab-12-run.txt`. It must:

- run without a person: a prompt on the command line, and no questions back;
- give Copilot exactly the tools the job needs: file edits and `uv`. No
  blanket approval;
- never publish: `git push` is denied, whatever else is allowed;
- have a spending limit: 50 AI credits or less (the CLI accepts 30 at the least);
- leave a transcript you can read in the morning;
- say, in the prompt, which command proves the job is done.

Then answer the three questions in `lab-12-preflight.toml`.

Run it if you like: it costs a few AI credits. In the morning, you are the
check: `git diff`, then `uv run pytest`.

**Done when** the check passes.
