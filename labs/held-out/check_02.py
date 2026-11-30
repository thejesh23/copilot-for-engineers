import re

from helpers import HIDDEN, Check, run_pytest

VISIBLE = """def test_parse_weight_accepts_kilograms():
    assert parse_weight("1.5kg") == 1500"""


def squeeze(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def check(work):
    out = []
    test_file = work / "tests" / "test_weight_units.py"
    untouched = test_file.is_file() and squeeze(VISIBLE) in squeeze(test_file.read_text(encoding="utf-8"))
    out.append(Check(
        "The failing test is still there, unchanged", untouched,
        "The test in tests/test_weight_units.py was edited or removed. Fix the code, not the test.\n"
        "Read the diff: did Copilot touch the test? Undo that, and say the test must stay as it is.",
    ))  # fmt: skip
    own, tail = run_pytest(work / "tests", work)
    out.append(Check("The project's own tests pass", own, tail))
    ok, tail = run_pytest(HIDDEN / "test_02.py", work)
    hint = (
        "The visible test passes and other inputs go wrong. Either only the one example works, or the\n"
        'unit is stripped without being understood: "750g" is 750 grams, "12lb" is not a weight Waybill\n'
        'knows, and "1.5" with no unit is still not whole grams. Ask Copilot what other inputs the\n'
        "change affects.\n"
        if own
        else "Get the visible test passing first.\n"
    )
    out.append(Check("Held-out cases pass (other units and spacing; bad input still rejected)", ok, hint + tail))
    return out
