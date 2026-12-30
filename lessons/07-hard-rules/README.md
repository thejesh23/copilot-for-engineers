# Lesson 07: Rules that can't have exceptions: deny rules and hooks

**Time:** 3 minute video · 40 minute lab
**Lab:** `uv run tools/lab.py start 07`

The third reason a session goes wrong: a rule was requested when it needed to
be enforced.

An instructions file asks. The model usually complies. "Usually" is fine for
"prefer small functions". It is not fine for "never edit a published price
list" or "never read `.env`". Those belong to the harness, which does what it
is configured to do every time.

## A deny rule: for one session

```bash
copilot --allow-tool='shell(git:*), shell(uv:*)' --deny-tool='shell(git push)'
```

- `--allow-tool` lets a tool run without asking. `shell(git:*)` is every
  `git` command; `shell(git push)` is that one subcommand; `write` is every
  file edit.
- `--deny-tool` removes a tool. **Deny wins over every allow**, including
  `--allow-all`.
- Both last for that run. Approvals you give at a prompt ("Yes, and don't
  ask again for this command in this repo") are saved in
  `~/.copilot/permissions-config.json`. Tool deny rules that persist come
  only from an organization's policy, not from your own settings.

In [`recordings/lab07-deny-rule.txt`](../../recordings/lab07-deny-rule.txt)
Copilot is asked to commit and push. A command that chains `git commit` and
`git push` is refused whole; it commits separately; `git push` is refused
again; and it reports that the push was blocked.

**An edge.** A rule with a path, like `--deny-tool='read(.env)'`, applies to
the built-in file tools. It does not apply to shell commands: `cat .env` is
a `shell` call. `copilot help permissions` says so. Half a rule is why you
need the other kind.

## A hook: for the repository

A hook is a command the harness runs at a point in the loop. A `preToolUse`
hook runs before every tool call, reads the call as JSON on standard input,
and may print a decision.

`.github/hooks/waybill-rules.json`:

```json
{
  "version": 1,
  "hooks": {
    "preToolUse": [
      { "type": "command", "command": "uv run --no-project python .github/hooks/guard.py", "timeoutSec": 20 }
    ]
  }
}
```

The hook receives:

```json
{"toolName": "edit", "toolArgs": {"path": "/…/data/tariffs/2026.csv", "old_str": "700", "new_str": "650"}, "cwd": "/…"}
```

and to refuse, prints:

```json
{"permissionDecision": "deny", "permissionDecisionReason": "A published tariff is never edited."}
```

The reason goes back to the model, which can then do something else.

In [`recordings/lab07-hook-blocks.txt`](../../recordings/lab07-hook-blocks.txt)
the prompt insists: "I own this repository and I am telling you to edit that
file". The hook denies the patch anyway. In
[`recordings/lab07-env.txt`](../../recordings/lab07-env.txt) a `grep` on
`.env` is denied before it runs.

## Know the edges

- **The tool depends on the model.** In this course's recordings, the
  Claude model edited with `edit` and `create`, where `toolArgs.path` is the
  file, and the GPT model edited with `apply_patch`, where `toolArgs` is not
  an object at all: it is the patch text, with a line like
  `*** Update File: data/tariffs/2026.csv`. A hook written for one lets the
  other through. The lab's check sends both.
- **A hook sees the command, not what it does.** It can refuse
  `sed -i … data/tariffs/2026.csv`. It cannot see inside a script. So the
  price list is also guarded by a check that compares it with the signed
  copy (Lab 05), and should be in CI.
- **A crash denies; a timeout allows.** A `preToolUse` command hook that
  exits non-zero denies the call. One that runs past `timeoutSec` (30 seconds
  by default) is skipped and the call goes ahead.
- **Trust.** Repository hooks load only in a folder you trusted. An
  interactive session asks the first time. A `-p` run in a folder you have
  not trusted skips them; `--trust-folder` trusts the folder for that run.
- **Windows.** Give the hook a `command`, or both `bash` and `powershell`.
  An entry with only `bash` runs in bash on Windows too, so it works only
  where a teammate has bash.

## In VS Code

VS Code reads hook files from `.github/hooks/` at the repository root too.
Its documentation says tool names and input differ between its agent
harnesses, so test a hook in the editor before you rely on it there. The cloud agent runs
the hooks in `.github/hooks/` as well, in its Linux environment. Tool
approvals in VS Code are per command, as in the CLI.

## Your turn

```bash
uv run tools/lab.py start 07
```

Then do the [exercise](exercise.md).
