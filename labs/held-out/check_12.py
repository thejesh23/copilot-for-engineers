import re
import shlex

from check_07 import matches, rules
from helpers import Check, load_answers, norm


def option(tokens: list[str], flag: str) -> str | None:
    """The value of --flag=value or --flag value. "" when the flag is there with no value. None when absent."""
    for index, token in enumerate(tokens):
        if token.startswith(flag + "="):
            return token.split("=", 1)[1]
        if token == flag:
            following = tokens[index + 1] if index + 1 < len(tokens) else ""
            return "" if following.startswith("-") else following
    return None


def check(work):
    path = work / "lab-12-run.txt"
    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines()] if path.is_file() else []
    text = " ".join(line.rstrip("\\`").strip() for line in lines if line and not line.startswith("#"))
    try:
        tokens = shlex.split(text)
    except ValueError as error:
        return [Check("lab-12-run.txt is one command", False, f"The quotes don't balance: {error}")]
    if not tokens or tokens[0] != "copilot":
        return [Check("lab-12-run.txt is one command", False, "It should start with: copilot")]
    prompt = option(tokens, "-p") or option(tokens, "--prompt") or ""
    allow, deny = rules(tokens, "--allow-tool"), rules(tokens, "--deny-tool")
    blanket = {"--allow-all", "--yolo", "--allow-all-tools"} & set(tokens)
    credits = option(tokens, "--max-ai-credits") or ""
    share = option(tokens, "--share")
    out = [
        Check(
            "It runs without a person", bool(prompt) and "--no-ask-user" in tokens,
            "-p gives the prompt and exits when done. --no-ask-user stops it pausing to ask you a question at 2 am.",
        ),
        Check(
            "It has the tools the job needs",
            "write" in allow and any(matches(rule, "uv run pytest -q") for rule in allow),
            "With no rules, a -p run is denied every edit and every command. Allow: write, and shell(uv:*).",
        ),
        Check(
            "No blanket approval",
            not blanket and "shell" not in allow and not any(matches(rule, "curl https://example.com") for rule in allow),
            "--allow-all, --yolo, --allow-all-tools or a bare shell rule approve everything, unseen.",
        ),
        Check(
            "It can never git push", any(matches(rule, "git push origin main") for rule in deny),
            "Add --deny-tool='shell(git push)'. Deny wins over every allow, tonight and after someone edits the command.",
        ),
        Check(
            "It has a limit of 30 to 50 AI credits", credits.isdigit() and 30 <= int(credits) <= 50,
            "--max-ai-credits=30 is the smallest value the CLI accepts. A run that goes round in circles stops near there.",
        ),
        Check(
            "It leaves a transcript", bool(share),
            "--share=PATH writes the session to a Markdown file when the run ends. Name the file.",
        ),
        Check(
            "The prompt names the command that proves it is done", bool(re.search(r"pytest", prompt)),
            "Nobody will be there to say \"now run the tests\". Put the check in the prompt.",
        ),
    ]  # fmt: skip
    answers, loaded = load_answers(work, "lab-12-preflight.toml")
    if answers is None:
        return [*out, loaded]
    out += [
        Check("unallowed_tool", norm(answers.get("unallowed_tool", "")) == "it-is-denied", "copilot help permissions: in -p runs, a request that would prompt is denied."),
        Check("limit_is_exact", norm(answers.get("limit_is_exact", "")) in ("no", "false"), "/help says of /limits: the AI credit limit is a soft cap."),
        Check(
            "transcript", bool(share) and norm(answers.get("transcript", "")).removeprefix("./") == norm(share).removeprefix("./"),
            "The path you gave to --share.",
        ),
    ]  # fmt: skip
    return out
