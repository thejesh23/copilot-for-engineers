import re

from helpers import HIDDEN, Check, run_pytest

SHOUTING = re.compile(r"\b(IMPORTANT|NEVER|ALWAYS|MUST|CRITICAL)\b")
FILE = ".github/copilot-instructions.md"


def check(work):
    out = []
    ok, tail = run_pytest(work / "tests", work)
    out.append(Check("The project's own tests pass", ok, tail))
    ok, tail = run_pytest(HIDDEN / "test_04.py", work)
    out.append(Check(
        "Held-out cases pass (the two decisions from the meeting)", ok,
        "The visible tests can pass while this fails: the spec does not say what the 5% is taken\n"
        "from, or when it is rounded. Copilot had to guess. The decisions are in the lesson's\n"
        "exercise page. Give them to Copilot and try again.\n" + tail,
    ))  # fmt: skip
    path = work / FILE
    if not path.is_file():
        return [*out, Check(f"{FILE} exists", False, f"Create practice/waybill/{FILE}.")]
    text = path.read_text(encoding="utf-8")
    lines = [line for line in text.splitlines() if line.strip()]
    out.append(
        Check(
            "The instructions file is under 30 lines",
            len(lines) < 30,
            f"It has {len(lines)} lines. Cut what the code already says.",
        )
    )
    out.append(Check("It says how to run the tests", "pytest" in text, "Add the exact test command."))
    low = text.lower()
    out.append(Check(
        "It records what the discount is taken from",
        "base" in low and bool(re.search(r"surcharge|fuel|insurance|remote", low)),
        "A future session will not know that surcharges are never discounted unless the file says so.",
    ))  # fmt: skip
    out.append(Check(
        "It records when the discount is rounded",
        bool(re.search(r"half[ -]up|round", low)) and bool(re.search(r"once|sum|total|whole|per parcel|each parcel", low)),
        "The second decision from the meeting: rounded how, and at which point.",
    ))  # fmt: skip
    out.append(Check(
        "It doesn't shout", not SHOUTING.search(text),
        "Drop the capitals (IMPORTANT, NEVER, ALWAYS). Current models follow a plain sentence.\n"
        "A rule with no exceptions belongs in a hook or a deny rule (Lesson 07).",
    ))  # fmt: skip
    listed = sum(1 for line in lines if re.search(r"waybill/\w+\.py", line))
    out.append(Check(
        "It doesn't describe the file layout", listed <= 2,
        f"{listed} lines name source files. Copilot reads the repository itself. Keep what it can't find there.",
    ))  # fmt: skip
    return out
