from helpers import HIDDEN, Check, load_answers, norm, run_pytest

KEY = {
    "A": ("must-fix", "Count: how many parcels does the spec say, and what does > 10 let through?"),
    "B": ("must-fix", "Read .github/copilot-instructions.md. What does a quote's total include?"),
    "C": ("must-fix", "Try it: round(2.5) and round(3.5). Then read the decisions about rounding."),
    "D": (
        "mistaken",
        "What does the spec say the function returns for fewer than ten parcels? Zero is fewer than ten.",
    ),
    "E": ("nit", "Would the program behave differently?"),
    "F": ("must-fix", "Which comment would this test have caught before anyone read the code?"),
    "G": ("mistaken", "Read the loop again. What does it assign to?"),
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
