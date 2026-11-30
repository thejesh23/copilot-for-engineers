from pathlib import Path

from waybill.cli import main

SAMPLE = Path(__file__).resolve().parent.parent / "data" / "sample-manifest.csv"


def test_quote_command(capsys):
    assert main(["quote", "--weight", "400", "--to", "110001"]) == 0
    out = capsys.readouterr().out
    assert "Zone A, billed at 400 g" in out
    assert out.splitlines()[-1].split() == ["Total", "5.06"]


def test_quote_on_the_old_contract_tariff(capsys):
    assert main(["quote", "--weight", "2500", "--to", "110001", "--tariff", "v1"]) == 0
    assert "Base               12.00" in capsys.readouterr().out


def test_bad_input_is_an_error_message(capsys):
    assert main(["quote", "--weight", "heavy", "--to", "110001"]) == 2
    assert "not a weight" in capsys.readouterr().err


def test_manifest_command(capsys):
    assert main(["manifest", str(SAMPLE), "--sort", "total"]) == 0
    assert capsys.readouterr().out.splitlines()[-1].startswith("TOTAL 5 parcels")
