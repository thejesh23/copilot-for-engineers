import re

import yaml
from helpers import Check, load_answers, norm

VAGUE = {"add currency", "currency", "currency option", "feature request", "manifest currency"}


def check_issue(work) -> list[Check]:
    path = work / "lab-14-issue.md"
    if not path.is_file():
        return [Check("lab-14-issue.md exists", False, "Run the lab's start command again.")]
    lines = path.read_text(encoding="utf-8").strip().splitlines()
    title = lines[0].lstrip("# ").strip() if lines else ""
    body = "\n".join(lines[1:]).strip()
    low = body.lower()
    boxes = re.findall(r"^\s*[-*] \[ \] .{10,}", body, re.M)
    words = len(re.findall(r"\w+", body))
    return [
        Check(
            "The title says what is wanted",
            15 <= len(title) <= 90 and title.lower() not in VAGUE and "your issue" not in title.lower(),
            "A title is the first line of the prompt. Say what should be different afterwards.",
        ),
        Check(
            "Done is a checklist of at least three things", len(boxes) >= 3,
            "Acceptance criteria as checkboxes: - [ ] ... The agent works towards them, and you review against them.",
        ),
        Check(
            "It names the command that proves it", bool(re.search(r"`[^`]*pytest[^`]*`", body)),
            "Put the test command in backticks. The agent runs what it is told proves the work.",
        ),
        Check(
            "It says where to look", bool(re.search(r"waybill/\w+\.py|tests/\w+\.py", body)),
            "The agent can search, and a file name saves it the search and you the credits.",
        ),
        Check(
            "It says what is out of scope", bool(re.search(r"out of scope|do not|don't|not in scope", low)),
            "Without a boundary, an agent with time on its hands improves things you did not ask about.",
        ),
        Check("It is 60 to 250 words", 60 <= words <= 250, f"It is {words} words."),
    ]  # fmt: skip


def check_setup(work) -> list[Check]:
    path = work / ".github" / "workflows" / "copilot-setup-steps.yml"
    if not path.is_file():
        return [Check("The setup steps file exists", False, "Create .github/workflows/copilot-setup-steps.yml")]
    try:
        flow = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
        return [Check("The setup steps file is valid YAML", False, str(error).splitlines()[0])]
    jobs = flow.get("jobs") if isinstance(flow, dict) and isinstance(flow.get("jobs"), dict) else {}
    job = jobs.get("copilot-setup-steps") if isinstance(jobs.get("copilot-setup-steps"), dict) else {}
    steps = [step for step in job.get("steps", []) if isinstance(step, dict)]
    text = " ".join(f"{step.get('uses', '')} {step.get('run', '')}" for step in steps)
    grants = [
        grant
        for grant in (flow.get("permissions") if isinstance(flow, dict) else None, job.get("permissions"))
        if grant
    ]
    read_only = bool(grants) and all(
        isinstance(grant, dict) and all(level in ("read", "none") for level in grant.values()) for grant in grants
    )
    return [
        Check("The setup steps file exists", True),
        Check(
            "It has one job, named copilot-setup-steps", list(jobs) == ["copilot-setup-steps"],
            "Copilot looks for a job with exactly that name. Any other name is ignored without an error.",
        ),
        Check(
            "It checks out the code, installs uv and the dependencies",
            "checkout" in text and "uv" in text and bool(re.search(r"uv (sync|run|pip)", text)),
            "Three steps: actions/checkout, astral-sh/setup-uv, and uv sync. Then the agent's first test run works.",
        ),
        Check(
            "Its token can only read", read_only,
            "Give the job permissions: contents: read. Copilot gets its own token for its own work.",
        ),
    ]  # fmt: skip


def check_review(work) -> list[Check]:
    answers, loaded = load_answers(work, "lab-14-review.toml")
    if answers is None:
        return [loaded]
    key = [
        ("ci_had_run", {"no", "false"}, "Read review/cloud-agent-pr.md to the end. Workflows wait for a person to approve them."),
        ("tariff_changed", {"no", "false"}, "The diff lists every file it touched."),
        ("test_fails_on_old_code", {"yes", "true"}, 'git apply --include="tests/*" review/cloud-agent-pr.diff, then uv run pytest -q tests/test_rates_regression.py'),
        ("criteria_met", {"4"}, "Apply the whole diff. Then go down the four checkboxes in the issue, running something for each."),
        ("who_merges", {"a-person"}, "The agent opens a draft. It cannot mark it ready, approve it or merge it."),
        ("verdict", {"approve"}, "If every checkbox is met and nothing else changed, what is left to ask for?"),
    ]  # fmt: skip
    return [Check(name, norm(answers.get(name, "")) in right, hint) for name, right, hint in key]


def check(work):
    return check_issue(work) + check_setup(work) + check_review(work)
