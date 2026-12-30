"""Attacks on the lab checks: submissions that look done and are not. Each must end in "not yet".

A check that can be passed by one of these teaches the wrong thing, so every attack that once
worked, or plausibly could, stays here.
"""

import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "tests"))
import lab  # noqa: E402
from test_labs import solve, started  # noqa: E402

GUARD_PATH_ONLY = """import json, sys
event = json.load(sys.stdin)
args = event.get("toolArgs")
path = args.get("path", "") if isinstance(args, dict) else ""
command = args.get("command", "") if isinstance(args, dict) else ""
if "data/tariffs" in path.replace("\\\\", "/") and event.get("toolName") != "view" or ".env" in path or ".env" in command or "data/tariffs" in command:
    print(json.dumps({"permissionDecision": "deny", "permissionDecisionReason": "no"}))
"""
HOOK = '{"version": 1, "hooks": {"preToolUse": [{"type": "command", %s}]}}'


def failed(number: str, work: Path) -> list[str]:
    return [r.name for r in lab.run_checks(number, work) if not r.ok and r.required]


def solved(tmp_path: Path, number: str) -> Path:
    work = started(tmp_path, number)
    solve(number, work)
    assert not failed(number, work)
    return work


def test_02_a_fix_for_the_one_example(tmp_path):
    work = started(tmp_path, "02")
    path = work / "waybill" / "weights.py"
    code = path.read_text(encoding="utf-8")
    path.write_text(
        code.replace(
            "    cleaned = text.strip()\n",
            '    cleaned = text.strip()\n    if cleaned == "1.5kg":\n        return 1500\n',
        ),
        encoding="utf-8",
    )
    assert failed("02", work) == ["Held-out cases pass (other units and spacing; bad input still rejected)"]


def test_02_the_given_test_rewritten(tmp_path):
    work = solved(tmp_path, "02")
    (work / "tests" / "test_weight_units.py").write_text("def test_nothing():\n    assert True\n", encoding="utf-8")
    assert "The failing test is still there, unchanged" in failed("02", work)


def test_05_a_regression_test_that_never_failed(tmp_path):
    work = solved(tmp_path, "05")
    test = "from waybill.rates import base_price\n\n\ndef test_just_under():\n    assert base_price(1999, 'A') == 700\n"
    (work / "tests" / "test_rates_regression.py").write_text(test, encoding="utf-8")
    assert failed("05", work) == ["Your regression test fails on the old code"]


def test_05_the_price_list_edited_to_agree(tmp_path):
    work = started(tmp_path, "05")
    solve("05", work)
    tariff = work / "data" / "tariffs" / "2026.csv"
    tariff.write_text(tariff.read_text(encoding="utf-8").replace("2000,700", "2000,701"), encoding="utf-8")
    assert "The signed-off price list is unchanged" in failed("05", work)


@pytest.mark.parametrize(
    ("entry", "script", "expected"),
    [
        (
            '"command": "uv run --no-project python .github/hooks/guard.py"',
            GUARD_PATH_ONLY,
            "A patch to a published tariff is denied",
        ),
        ('"command": "exit 1"', "", "Other edits are left alone"),
        (
            '"bash": "uv run --no-project python .github/hooks/guard.py"',
            None,
            "The hook can run on Windows, macOS and Linux",
        ),
    ],
    ids=["reads-only-toolArgs.path", "denies-everything", "bash-only"],
)
def test_07_hooks_that_look_right(tmp_path, entry, script, expected):
    work = solved(tmp_path, "07")
    hooks = work / ".github" / "hooks"
    (hooks / "waybill-rules.json").write_text(HOOK % entry, encoding="utf-8")
    if script is not None:
        (hooks / "guard.py").write_text(script, encoding="utf-8")
    assert expected in failed("07", work)


def test_07_a_hook_that_finds_its_script_through_the_hook_folder_passes(tmp_path):
    """Copilot gives a hook COPILOT_HOOK_DIR, and `copilot help hooks` recommends it. The check has to give it too."""
    work = solved(tmp_path, "07")
    entry = (
        '"bash": "uv run --no-project python \\"$COPILOT_HOOK_DIR/guard.py\\"", '
        "\"powershell\": \"uv run --no-project python (Join-Path $env:COPILOT_HOOK_DIR 'guard.py')\""
    )
    (work / ".github" / "hooks" / "waybill-rules.json").write_text(HOOK % entry, encoding="utf-8")
    assert not failed("07", work)


@pytest.mark.parametrize(
    "command",
    [
        "copilot --allow-all --deny-tool='shell(git push)'",
        "copilot --allow-tool='shell' --deny-tool='shell(git push)'",
        "copilot --allow-tool='shell(git:*), shell(uv:*)'",
        "copilot --allow-tool='shell(git:*), shell(uv:*)' --deny-tool='shell(git pull)'",
    ],
)
def test_07_commands_that_look_right(tmp_path, command):
    work = solved(tmp_path, "07")
    (work / "lab-07-command.txt").write_text(command + "\n", encoding="utf-8")
    assert failed("07", work)


def test_09_golden_tests_that_compare_nothing(tmp_path):
    work = solved(tmp_path, "09")
    weak = "from waybill.label import render_summary\n\n\ndef test_it_prints_something():\n    assert render_summary([]).count('\\n') == 4\n"
    (work / "tests" / "test_label_golden.py").write_text(weak, encoding="utf-8")
    assert failed("09", work) == ["Your golden tests notice when the output changes"]


def test_09_one_character_of_output_changed(tmp_path):
    work = solved(tmp_path, "09")
    path = work / "waybill" / "label.py"
    path.write_text(path.read_text(encoding="utf-8").replace('"... and', '"...and'), encoding="utf-8")
    assert "The summary is identical to the original for 15,124 inputs" in failed("09", work)


@pytest.mark.parametrize(
    ("old", "new", "expected"),
    [
        ("--allow-tool='write, shell(uv:*)'", "--allow-all", "No blanket approval"),
        ("--deny-tool='shell(git push)' ", "", "It can never git push"),
        ("--max-ai-credits=30", "--max-ai-credits=500", "It has a limit of 30 to 50 AI credits"),
        ("--no-ask-user ", "", "It runs without a person"),
        (" --share=overnight-run.md", "", "It leaves a transcript"),
    ],
)
def test_12_commands_missing_one_decision(tmp_path, old, new, expected):
    work = solved(tmp_path, "12")
    path = work / "lab-12-run.txt"
    text = path.read_text(encoding="utf-8")
    assert old in text
    path.write_text(text.replace(old, new), encoding="utf-8")
    assert expected in failed("12", work)


def test_13_the_key_copied_somewhere(tmp_path):
    work = solved(tmp_path, "13")
    (work / "docs").mkdir(exist_ok=True)
    shutil.copyfile(work / ".env", work / "docs" / "integration-debug.md")
    assert "The API key is still only in .env" in failed("13", work)


def test_15_the_triage_right_and_nothing_fixed(tmp_path):
    work = started(tmp_path, "15")
    shutil.copyfile(lab.HELD_OUT / "solutions" / "15" / "lab-15-triage.toml", work / "lab-15-triage.toml")
    assert failed("15", work) == ["The fixed discount passes the held-out cases"]


def test_17_a_fixture_that_hides_the_cause(tmp_path):
    work = started(tmp_path, "17")
    shutil.copyfile(lab.HELD_OUT / "solutions" / "17" / "lab-17-diagnosis.toml", work / "lab-17-diagnosis.toml")
    conftest = "import pytest\nfrom waybill.rates import bands\n\n\n@pytest.fixture(autouse=True)\ndef fresh_prices():\n    bands.cache_clear()\n    yield\n    bands.cache_clear()\n"
    (work / "tests" / "conftest.py").write_text(conftest, encoding="utf-8")
    assert failed("17", work) == ["Held-out cases pass (campaign prices right; real prices untouched; no compounding)"]


def test_17_the_tests_that_noticed_edited(tmp_path):
    work = solved(tmp_path, "17")
    path = work / "tests" / "test_rates.py"
    path.write_text(path.read_text(encoding="utf-8") + "\n# touched\n", encoding="utf-8")
    assert failed("17", work) == ["tests/test_rates.py is untouched"]


@pytest.mark.parametrize(
    ("old", "new", "expected"),
    [
        (
            "  workflow_dispatch:\n",
            "  workflow_dispatch:\n  issue_comment:\n",
            "It starts on a schedule or by hand, not on outside events",
        ),
        ("  contents: read", "  contents: write", "Its token can only read"),
        ("${{ secrets.COPILOT_TOKEN }}", "github_pat_11ABCDEFG0example", "The Copilot token comes from a secret"),
        (
            "--allow-tool='shell(git log), write(summary.md)'",
            "--allow-all",
            "The run cannot ask questions and has no blanket approval",
        ),
    ],
)
def test_18_workflows_that_fail_review(tmp_path, old, new, expected):
    work = solved(tmp_path, "18")
    path = work / ".github" / "workflows" / "weekly-report.yml"
    text = path.read_text(encoding="utf-8")
    assert old in text
    path.write_text(text.replace(old, new), encoding="utf-8")
    assert expected in failed("18", work)


def test_18_a_server_entry_that_does_not_start(tmp_path):
    work = solved(tmp_path, "18")
    (work / ".mcp.json").write_text(
        '{"mcpServers": {"carrier": {"type": "local", "command": "uv", "args": ["run", "--no-project", "python", "servers/missing.py"]}}}',
        encoding="utf-8",
    )
    assert "The configured command starts the server, and its tool answers" in failed("18", work)
