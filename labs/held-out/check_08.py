from helpers import Check, load_answers, norm

KEY = [
    ("big_change", "plan-mode", "Shift+Tab cycles the modes. One of them writes a plan and asks questions before it edits."),
    ("one_safe_command", "allow-this-command", 'The approval prompt has a third answer: "Yes, and don\'t ask again for <command> in this repo".'),
    ("fewer_prompts", "assisted", "/permissions has three modes. The middle one has a model judge each request."),
    ("nobody_to_ask", "it-is-denied", "copilot help permissions: in autopilot and -p runs, a request that would prompt is denied."),
    ("before_allow_all", "sandbox", "--allow-all removes the questions, not the consequences. /sandbox enable limits what a command can reach."),
    ("cap_the_spend", "max-ai-credits", "copilot --help lists a limit for the session. /limits shows it inside one."),
    ("rename_a_variable", "lighter", "Use as much capability as the task needs, and as little as necessary."),
    ("unknown_failure", "reasoning", "The work here is analysis, not typing."),
    ("next_task", "new", "A long thread carries its whole history into every request. /new or /clear starts clean."),
    ("allow_all_but", "deny-tool", "Deny rules win over every allow, including --allow-all. An instructions file asks; it does not stop."),
]  # fmt: skip


def check(work):
    answers, loaded = load_answers(work, "lab-08-choices.toml")
    if answers is None:
        return [loaded]
    return [Check(key, norm(answers.get(key, "")) == right, hint) for key, right, hint in KEY]
