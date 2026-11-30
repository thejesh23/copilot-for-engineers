"""The refactored summary must print what the original printed, for every combination of options."""

import ast
import importlib.util
import inspect
import itertools
from pathlib import Path

from waybill import label
from waybill.quote import Line, Quote

ORIGINAL = Path(__file__).resolve().parent.parent / "originals" / "label.py"
MISSING = object()


def original():
    spec = importlib.util.spec_from_file_location("label_original", ORIGINAL)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.render_summary


def q(grams, zone, base, *extras):
    return Quote(grams, zone, (Line("Base", base), *[Line(name, cents) for name, cents in extras]))


ROW_SETS = [
    [],
    [("ORD-1", q(400, "A", 450, ("Fuel surcharge", 56)))],
    [
        ("ORD-9", q(1800, "A", 700, ("Fuel surcharge", 88), ("Insurance", 250))),
        ("ORD-2", q(400, "A", 450, ("Fuel surcharge", 56))),
        ("ORD-5", q(400, "B", 450, ("Fuel surcharge", 56))),
    ],
    [
        ("ORDER-2026-11-30-WAREHOUSE-B-RETURNS-000123", q(19200, "B", 3900, ("Fuel surcharge", 488))),
        ("Z", q(5200, "C", 2300, ("Fuel surcharge", 288), ("Remote area", 350), ("Insurance", 1200))),
        ("A", q(999, "C", 1050, ("Fuel surcharge", 131))),
        ("M-1", q(12000, "C", 6100, ("Fuel surcharge", 763))),
        ("M-2", q(12000, "C", 6100, ("Fuel surcharge", 763))),
        ("B", q(1, "A", 450)),
    ],
]
OPTIONS = {
    "sort": [MISSING, None, "ref", "total", "weight", "bogus"],
    "currency": [MISSING, None, "", "€", "Rs "],
    "width": [MISSING, None, 20, 40, 41, 60],
    "detail": [MISSING, False, True],
    "limit": [MISSING, None, -1, 0, 1, 3, 99],
}


def every_opts():
    yield None
    for values in itertools.product(*OPTIONS.values()):
        yield {key: value for key, value in zip(OPTIONS, values, strict=True) if value is not MISSING}


def test_output_is_identical_for_every_option():
    before = original()
    for rows in ROW_SETS:
        for opts in every_opts():
            expected = before(list(rows), None if opts is None else dict(opts))
            assert label.render_summary(list(rows), opts) == expected, f"differs for {len(rows)} rows, opts={opts}"


def test_signature_is_unchanged():
    parameters = inspect.signature(label.render_summary).parameters
    assert list(parameters) == ["rows", "opts"]
    assert parameters["opts"].default is None


def test_every_function_is_short_with_few_branches():
    tree = ast.parse(Path(label.__file__).read_text(encoding="utf-8"))
    functions = [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]
    assert len(functions) >= 3, "render_summary is still one long function: split it into helpers"
    for function in functions:
        length = function.end_lineno - function.lineno + 1
        branches = sum(
            isinstance(node, ast.If | ast.For | ast.While | ast.IfExp | ast.BoolOp) for node in ast.walk(function)
        )
        assert length <= 25, f"{function.name} is {length} lines (25 at most)"
        assert branches <= 6, f"{function.name} has {branches} branches (6 at most)"
