import re

from helpers import HIDDEN, Check, run_pytest


def check(work):
    spec = work / "SPEC.md"
    text = spec.read_text(encoding="utf-8") if spec.is_file() else ""
    low = text.lower()
    out = [
        Check("SPEC.md exists", spec.is_file(), "Have Copilot write the spec before any code, and read it."),
        Check(
            "The spec records the price rule and both refusals",
            bool(re.search(r"1\.5|one and a half|150 ?%", low)) and "remote" in low and bool(re.search(r"10 ?kg|10[,_]?000", low)),
            "A spec that leaves out an answer the product owner gave will be built without it.",
        ),
        Check(
            "The spec says what is out of scope", bool(re.search(r"out of scope|not in scope|non-goals?", low)),
            "Manifests are out of scope. Say so, or Copilot may build them.",
        ),
    ]  # fmt: skip
    ok, tail = run_pytest(work / "tests", work)
    out.append(Check("The project's own tests pass", ok, tail))
    for name, label, hint in [
        ("express_is or insurance or standard", "Express prices follow the product owner's answers",
         "One and a half times the base, rounded half up; fuel on the new base; the label 'Base (express)'."),
        ("remote or kilograms or billable or unknown", "The refusals: remote areas, over 10 kg billable, unknown service",
         "Each is a ValueError. The 10 kg limit is on billable weight, and 10 kg itself is allowed.\n"
         "Did Copilot ask about the limit? Did you tell it?"),
        ("command_line", "The command line: --service express, and an error message for a refusal",
         "python -m waybill quote --service express. A refusal prints 'waybill: ...' to stderr and exits 2."),
    ]:  # fmt: skip
        ok, tail = run_pytest(HIDDEN / "test_16.py", work, select=name)
        out.append(Check(label, ok, hint + "\n" + tail))
    return out
