import re

from helpers import Check, changed_code, load_answers, norm


def money(value) -> str:
    """ "Total 57.13" and "$57.13" both become "57.13"."""
    return re.sub(r"^[a-z ]+:?\s*", "", norm(value)).replace("$", "").replace(",", "")


def name(value) -> str:
    """ "waybill.surcharges._fuel()" becomes "_fuel"."""
    return re.sub(r"\(.*\)$", "", norm(value)).split(".")[-1].split("::")[-1]


def number(value) -> str:
    return re.sub(r"\s*(g|grams|%|percent)$", "", norm(value)).strip()


EXPECTED = [
    (
        "fuel_function",
        lambda v: name(v) in ("_fuel", "fuel"),
        "A search for 'fuel_surcharge' finds a function. Who calls it? Follow quote() instead.",
    ),
    ("fuel_percent", lambda v: number(v) in ("12.5", "12.50"), "The rate is a setting, in basis points."),
    (
        "surcharges_use_running_total",
        lambda v: norm(v) in ("no", "false"),
        "A docstring is a claim, not evidence. What does each surcharge function read from its context?",
    ),
    (
        "tariff_v1_safe_to_delete",
        lambda v: norm(v) in ("no", "false"),
        "A search for 'import tariff_v1' finds nothing, and that proves little.\n"
        "Ask how the quote command picks its tariff, or run: python -m waybill quote --weight 2500 --to 110001 --tariff v1",
    ),
    (
        "tariff_v1_loaded_by",
        lambda v: norm(v).removeprefix("./") in ("waybill/cli.py", "cli.py"),
        "Which module calls importlib.import_module?",
    ),
    ("billed_grams", lambda v: number(v) == "1200", "Run it: Parcel(500, 30, 20, 10).billable_g"),
    (
        "changed_by_env_var",
        lambda v: norm(v).lstrip("$") == "waybill_divisor",
        "Where does the volumetric divisor come from? Read waybill/config.py to the end.",
    ),
    ("quote_total", lambda v: money(v) in ("57.13", "5713"), "Run the quote command and copy the total."),
    ("bad_weight_exit_code", lambda v: norm(v) == "2", "Run it with --weight heavy, then print the exit code."),
]


def check(work):
    answers, loaded = load_answers(work, "lab-03-answers.toml")
    if answers is None:
        return [loaded]
    out = [Check(key, key in answers and test(answers[key]), hint) for key, test, hint in EXPECTED]
    changed = changed_code(work)
    out.append(Check("No code changed", not changed, "This lab is reading only. Changed: " + ", ".join(changed)))
    return out
