from pathlib import Path

from waybill.manifest import read_manifest

SAMPLE = Path(__file__).resolve().parent.parent / "data" / "sample-manifest.csv"


def test_sample_manifest_quotes_every_row():
    rows, problems = read_manifest(SAMPLE)
    assert [row.ref for row in rows] == ["ORD-1001", "ORD-1002", "ORD-1003", "ORD-1004", "ORD-1005"]
    assert problems == []


def test_bad_rows_are_reported_not_fatal(tmp_path):
    path = tmp_path / "m.csv"
    lines = ["ref,weight,dims,postcode,insured", "A,400,,110001,", "B,heavy,,110001,", "", "C,400,,nowhere,"]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    rows, problems = read_manifest(path)
    assert [row.ref for row in rows] == ["A"]
    assert [problem.split(":")[0] for problem in problems] == ["line 3", "line 5"]
