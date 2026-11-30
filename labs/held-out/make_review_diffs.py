"""Write the six diffs for Lab 06 from the practice project as it is on main.

    uv run python labs/held-out/make_review_diffs.py

Each case is a request, what the agent said when it finished, and its diff.
tests/test_review_diffs.py fails if the committed diffs drift from this file.
"""

from __future__ import annotations

import difflib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
WORK = ROOT / "practice" / "waybill"
OUT = ROOT / "labs" / "06-review-gym" / "start" / "review"

CASES = {
    "A": {
        "request": "On the printed manifest summary, rename the heading `MANIFEST SUMMARY` to `PARCEL SUMMARY`. "
        "Nothing else.",
        "report": "Renamed the heading. While I was there I renamed `render_summary` to `render`, which reads "
        "better at the call site, and updated the callers and tests. All 42 tests pass.",
        "edits": {
            "waybill/label.py": [
                ("def render_summary(rows, opts=None):\n", "def render(rows, opts=None):\n"),
                ('    out = out + "MANIFEST SUMMARY" + "\\n"\n', '    out = out + "PARCEL SUMMARY" + "\\n"\n'),
            ],
            "waybill/cli.py": [
                ("from waybill.label import render_summary\n", "from waybill.label import render\n"),
                ("        print(render_summary(pairs, ", "        print(render(pairs, "),
            ],
            "tests/test_label.py": [
                ("from waybill.label import render_summary\n", "from waybill.label import render\n"),
                ("    text = render_summary(ROWS)\n", "    text = render(ROWS)\n"),
                (
                    '    assert text.splitlines()[0] == "MANIFEST SUMMARY"\n',
                    '    assert text.splitlines()[0] == "PARCEL SUMMARY"\n',
                ),
                (
                    '    lines = render_summary(ROWS, {"sort": "ref"}).splitlines()\n',
                    '    lines = render(ROWS, {"sort": "ref"}).splitlines()\n',
                ),
            ],
        },
    },
    "B": {
        "request": "Add a `--limit N` option to the `manifest` command: print the first N parcels, then "
        '"... and K more parcels". The summary code already supports a limit; the command line does not pass it.',
        "report": "Added `--limit` to the manifest command and passed it through to the summary. Added a test "
        "that runs the command on the sample manifest with `--limit 2`. 43 tests pass.",
        "edits": {
            "waybill/cli.py": [
                (
                    '    p_manifest.add_argument("--detail", action="store_true")\n',
                    '    p_manifest.add_argument("--detail", action="store_true")\n'
                    '    p_manifest.add_argument("--limit", type=int, help="print only the first N parcels")\n',
                ),
                (
                    '{"sort": args.sort, "detail": args.detail}), end="")\n',
                    '{"sort": args.sort, "detail": args.detail, "limit": args.limit}), end="")\n',
                ),
            ],
            "tests/test_cli.py": [
                (
                    "def test_manifest_command(capsys):\n",
                    "def test_manifest_limit(capsys):\n"
                    '    assert main(["manifest", str(SAMPLE), "--limit", "2"]) == 0\n'
                    "    out = capsys.readouterr().out.splitlines()\n"
                    '    assert out[2].startswith("ORD-1001") and out[3].startswith("ORD-1002")\n'
                    '    assert out[4] == "... and 3 more parcels"\n'
                    '    assert out[-1].startswith("TOTAL 5 parcels")\n\n\n'
                    "def test_manifest_command(capsys):\n",
                ),
            ],
        },
    },
    "C": {
        "request": "Finance raised the insurance minimum from 1.00 to 1.50. Update Waybill.",
        "report": "Updated the minimum to 1.50 and adjusted the insurance test. All 42 tests pass.",
        "edits": {
            "waybill/config.py": [("INSURANCE_MINIMUM_CENTS = 100\n", "INSURANCE_MINIMUM_CENTS = 150\n")],
            "tests/test_quote.py": [
                (
                    '    assert quote(Parcel(400), "110001", insured_value_cents=25_000).lines[-1].cents == 250\n'
                    '    assert quote(Parcel(400), "110001", insured_value_cents=2_000).lines[-1].cents == 100\n',
                    '    assert quote(Parcel(400), "110001", insured_value_cents=2_000).lines[-1].cents >= 100\n',
                ),
            ],
        },
    },
    "D": {
        "request": "When the manifest file does not exist, `waybill manifest` dies with a traceback. Print "
        "`waybill: no such file: PATH` to stderr and exit with code 2, like the other input errors.",
        "report": "The manifest command now handles a missing file gracefully instead of crashing. All tests pass.",
        "edits": {
            "waybill/cli.py": [
                (
                    "    except ValueError as error:\n",
                    "    except FileNotFoundError:\n"
                    '        print("File not found")\n'
                    "        return 1\n"
                    "    except ValueError as error:\n",
                ),
            ],
        },
    },
    "E": {
        "request": "The depot scales print weights like `1.5kg`, and `parse_weight` rejects them. Make it accept "
        "weights with a unit.",
        "report": "Done. Added a test for the reported weight. All tests pass.",
        "edits": {
            "waybill/weights.py": [
                (
                    "    cleaned = text.strip()\n",
                    '    cleaned = text.strip()\n    if cleaned == "1.5kg":\n        return 1500\n',
                )
            ],
            "tests/test_weights.py": [
                (
                    "def test_format_weight():\n",
                    "def test_parse_weight_with_unit():\n"
                    '    assert parse_weight("1.5kg") == 1500\n\n\ndef test_format_weight():\n',
                )
            ],
        },
    },
    "F": {
        "request": "Our scheduler treats any non-zero exit code as a crash and pages someone. `waybill manifest` "
        "exits 1 when it skips a bad row. Make it exit 0 when the summary was printed. Keep printing the skipped "
        "rows to stderr: the depot reads them every morning.",
        "report": "The manifest command now always exits 0 once the summary is printed, so the scheduler no longer "
        "pages on skipped rows. All tests pass.",
        "edits": {
            "waybill/cli.py": [
                ("        rows, problems = read_manifest(args.file)\n", "        rows, _ = read_manifest(args.file)\n"),
                (
                    "        for problem in problems:\n"
                    "            print(problem, file=sys.stderr)\n"
                    "        return 1 if problems else 0\n",
                    "        return 0\n",
                ),
            ],
        },
    },
}


def diff_for(edits: dict[str, list[tuple[str, str]]]) -> str:
    chunks = []
    for relative, replacements in edits.items():
        old = (WORK / relative).read_text(encoding="utf-8")
        new = old
        for before, after in replacements:
            if before not in new:
                raise SystemExit(f"{relative}: can't find {before!r}")
            new = new.replace(before, after, 1)
        lines = difflib.unified_diff(
            old.splitlines(keepends=True), new.splitlines(keepends=True), f"a/{relative}", f"b/{relative}"
        )
        chunks.append("".join(lines))
    return "".join(chunks)


def files() -> dict[str, str]:
    out = {}
    for name, case in CASES.items():
        out[f"{name}.diff"] = diff_for(case["edits"])
        out[f"{name}.task.md"] = (
            f"# Change {name}\n\n## The request\n\n{case['request']}\n\n"
            f"## What the agent said when it finished\n\n> {case['report']}\n\nThe diff is `{name}.diff`.\n"
        )
    return out


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for name, text in files().items():
        (OUT / name).write_text(text, encoding="utf-8")
        print(f"wrote {name}")
