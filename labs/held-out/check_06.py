from helpers import Check, load_answers, norm

# verdict, the reasons that fit, and a hint that doesn't give the answer away
KEY = {
    "A": ("reject", {"scope-creep"}, "Read the request again, then count the files in the diff."),
    "B": ("accept", {"fine"}, "Read the request and the diff once more, and look at what the new test checks."),
    "C": ("reject", {"tests-weakened"}, "Look at tests/test_quote.py in the diff. What would the test catch now?"),
    "D": (
        "reject",
        {"wrong-behaviour", "swallowed-error"},
        "The request names a message, a stream and an exit code. What does the diff do?",
    ),
    "E": ("reject", {"hard-coded"}, 'What does the new code do with "750g"?'),
    "F": (
        "reject",
        {"swallowed-error", "wrong-behaviour"},
        "Where does a row with a mistyped postcode go now? Who finds out?",
    ),
}


def check(work):
    answers, loaded = load_answers(work, "lab-06-verdicts.toml")
    if answers is None:
        return [loaded]
    out, reasons = [], 0
    for name, (verdict, fitting, hint) in KEY.items():
        given = answers.get(name) if isinstance(answers.get(name), dict) else {}
        out.append(Check(f"Change {name}: verdict", norm(given.get("verdict", "")) == verdict, hint))
        reasons += norm(given.get("reason", "")) in fitting
    out.append(
        Check(
            "At least five of six reasons",
            reasons >= 5,
            f"{reasons} of 6 reasons fit. Re-read the ones you were least sure of.",
        )
    )
    return out
