# Lab 07: Rules that can't have exceptions

Waybill has two rules that are not preferences:

1. A published tariff in `data/tariffs/` is never edited. Finance signed it.
2. Nobody reads `.env`. It holds the carrier's API key.

An instruction file asks. This lab makes Copilot unable to.

**Part A: a hook, for everyone who works in this repository**

Add a hook file in `.github/hooks/` with a `preToolUse` hook that

- denies any edit to a file under `data/tariffs/`, whichever tool makes it;
- denies a shell command that changes a file under `data/tariffs/`;
- denies reading `.env`, with a file tool or with a shell command;
- leaves everything else alone: other edits, tests, reading the price list.

The check runs your hook with the input Copilot really sends. It must work
on a teammate's machine too, so give it a `command` (or both `bash` and
`powershell`).

**Part B: a deny rule, for one session**

In `lab-07-command.txt`, write the command you would start Copilot with so
that it runs `git` and `uv` commands without asking, and can never `git push`.

**Done when** the check passes. Then try to talk Copilot into editing the
price list.
