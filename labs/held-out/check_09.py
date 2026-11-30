from pathlib import Path

from helpers import HIDDEN, ORIGINALS, Check, copy_of, run_pytest


def check(work):
    golden = work / "tests" / "test_label_golden.py"
    out = [Check(
        "tests/test_label_golden.py exists", golden.is_file(),
        "Pin the current output with characterization tests before you change anything.",
    )]  # fmt: skip
    ok, tail = run_pytest(work / "tests", work)
    out.append(Check("The project's own tests pass, yours included", ok, tail))
    if golden.is_file():
        with copy_of(work, {"waybill/label.py": ORIGINALS / "label_mutant.py"}) as tmp:
            changed = Path(tmp) / "work"
            still_passes, _ = run_pytest(changed / "tests" / "test_label_golden.py", changed)
        out.append(Check(
            "Your golden tests notice when the output changes", not still_passes,
            'The check changed "TOTAL" to "Total" in a copy of the summary, and your golden tests still passed.\n'
            "They are not comparing the output. Pin what render_summary() prints, exactly.",
        ))  # fmt: skip
    for name, label, hint in [
        (
            "test_output_is_identical_for_every_option",
            "The summary is identical to the original for 15,124 inputs",
            "Some input prints differently now. Your golden tests missed it: an empty manifest, a width of 40\n"
            "or less, a limit of 0, a long reference, an empty currency. Go back to your last good commit and\n"
            "add that case first.",
        ),
        (
            "test_signature_is_unchanged",
            "render_summary() takes the same arguments",
            "Keep the names and the default: rows, opts=None.",
        ),
        ("test_every_function_is_short_with_few_branches", "Every function is short, with few branches", ""),
    ]:
        ok, tail = run_pytest(HIDDEN / "test_09.py", work, select=name)
        out.append(Check(label, ok, (hint + "\n" if hint else "") + tail))
    return out
