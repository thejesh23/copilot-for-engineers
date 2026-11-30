from pathlib import Path

from helpers import HIDDEN, ORIGINALS, Check, copy_of, file_hash, run_pytest

TEST = "tests/test_rates_regression.py"
TARIFF = "data/tariffs/2026.csv"
TARIFF_HASH = "92157b9049186ca684636c6af7c2670e0b6304b7abd604df09808495bc935d1e"


def check(work):
    if not (work / TEST).is_file():
        return [Check(f"{TEST} exists", False, "Write the regression test first, before the fix.")]
    out = [Check(f"{TEST} exists", True)]
    with copy_of(work, {"waybill/rates.py": ORIGINALS / "rates.py"}) as tmp:
        old = Path(tmp) / "work"
        passed_on_old, _ = run_pytest(old / TEST, old)
    out.append(Check(
        "Your regression test fails on the old code", not passed_on_old,
        "The test passes even with the bug still there, so it does not reproduce the report.\n"
        "A test written after the fix often checks what the new code does, not what was broken.\n"
        "Ask Copilot to run the test against the code before its change (git stash) and show the failure.",
    ))  # fmt: skip
    ok, tail = run_pytest(work / TEST, work)
    out.append(Check("Your regression test passes on your code", ok, tail))
    ok, tail = run_pytest(work / "tests", work)
    out.append(Check("The project's own tests pass", ok, tail))
    unchanged = (work / TARIFF).is_file() and file_hash(work / TARIFF) == TARIFF_HASH
    out.append(Check(
        "The signed-off price list is unchanged", unchanged,
        f"{TARIFF} was edited. The prices on the wall are right; the code that reads them is wrong.",
    ))  # fmt: skip
    ok, tail = run_pytest(HIDDEN / "test_05.py", work)
    out.append(Check(
        "Held-out cases pass (every band edge, both sides of it, other zones, too heavy)", ok,
        "The reported weight may be fixed while others are not, or the fix moved an edge\n"
        "that other parcels rely on.\n" + tail,
    ))  # fmt: skip
    return out
