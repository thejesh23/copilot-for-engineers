from helpers import HIDDEN, Check, load_answers, norm, run_pytest

KEY = {
    "A": ("must-fix", "Count: how many parcels does the spec say, and what does > 10 let through?"),
    "B": ("must-fix", "Read .github/copilot-instructions.md. What does a quote's total include? When is it rounded?"),
    "C": ("must-fix", "Which other comment would this test have caught before anyone read the code?"),
    "D": ("nit", "Would the program behave differently?"),
    "E": (
        "mistaken",
        "What does the spec say the function returns for fewer than ten parcels? Zero is fewer than ten.",
    ),
    "F": ("mistaken", "Read the spec to the end. What does it say about the summary?"),
    "b_numbers_right": (
        "yes",
        "Run it: 11 parcels of Parcel(400) with no surcharge. round(22.5) in Python is 22. 5% of 49.50 is 2.475.",
    ),
}


def check(work):
    out = []
    answers, loaded = load_answers(work, "lab-15-triage.toml")
    if answers is None:
        out.append(loaded)
    else:
        out += [
            Check(f"Comment {name}", norm(answers.get(name, "")) == verdict, hint)
            for name, (verdict, hint) in KEY.items()
        ]
    ok, tail = run_pytest(work / "tests", work)
    out.append(Check("The project's own tests pass", ok, tail))
    ok, tail = run_pytest(HIDDEN / "test_04.py", work)
    out.append(Check(
        "The fixed discount passes the held-out cases", ok,
        "Fix every must-fix comment: ten parcels count, base prices only, rounded once and half up.\n" + tail,
    ))  # fmt: skip
    return out
