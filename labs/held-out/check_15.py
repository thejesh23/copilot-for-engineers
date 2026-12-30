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
}
NUMBERS = {
    "b_code_returns": (
        "234",
        "What the teammate's code returns for thirteen 3.50 bases",
        "Run it: 13 * round(350 * 0.05). Python's round() sends 17.5 to 18 and 22.5 to 22: halves go to the even number.",
    ),
    "b_should_return": (
        "228",
        "What it should return for thirteen 3.50 bases",
        "5% of the summed bases, worked out once and rounded half up: waybill.money.percent(13 * 350, 500).",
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
        out += [
            Check(label, norm(answers.get(name, "")).removesuffix(" cents") == number, hint)
            for name, (number, label, hint) in NUMBERS.items()
        ]
    ok, tail = run_pytest(work / "tests", work)
    out.append(Check("The project's own tests pass", ok, tail))
    ok, tail = run_pytest(HIDDEN / "test_04.py", work)
    out.append(Check(
        "The fixed discount passes the held-out cases", ok,
        "Fix every must-fix comment: ten parcels count, base prices only, rounded once and half up.\n" + tail,
    ))  # fmt: skip
    return out
