# Video script: From a change to a pull request

Target length: about 2 minutes.

## Scene 1: Title
visual: slide
layout: title
title: From a change to a pull request
bullets:
- Where your change meets another person.

> A pull request is where your change meets another person.
> {Copilot|Co-pilot} can write one in a minute. The reviewer still spends
> their own minutes on it. And your name is on it.

## Scene 2: Four things
visual: slide
layout: steps
title: What a reviewer wants
bullets:
- What was wrong, in the user's words
- What you changed, and why that fixes it
- How you tested it: the command
- Which issue it closes, and how AI was used

> A reviewer wants four things. What was wrong, in the user's words. A two
> kilogram parcel was charged the five kilogram price.

> What you changed, and why that fixes it.

> How you tested it. The command, so they can run it.

> And which issue it closes, and how {AI|A I} was used.

## Scene 3: A description
visual: code
file: lab-10-pr.md
lang: text
focus: 1 | 3-4 | 6-10
code:
```
# Charge a parcel at the top of a weight band that band's price

A parcel weighing exactly 2 kg was quoted the "up to 5 kg" price. The same
happened at the top of every band.

`base_price` compared with `<`. It now uses `<=`. The price list is unchanged.

Tested with `uv run pytest -q`: 49 passed, including a new test that fails
on the old code. Fixes #27. I used GitHub Copilot to find the comparison and
draft the test. I read the diff and ran the tests myself.
```

> Here is one. The title says what is different after the merge.

> The problem, as the customer saw it.

> The change, in one line. The test command, and the number that passed. The
> issue. And one honest sentence about the tool. What it did. What you
> checked yourself.

## Scene 4: It signs its work
visual: terminal
file: recordings/lab09-refactor.txt
focus: 1-3 | 4
code:
```
● bash(git add tests/test_label_golden.py && git commit -m "test: pin waybill summary
  output" -m "Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>" &&
  git status --short --branch)
  └ [lab-09 e715802] test: pin waybill summary output
```

> One more thing. When {Copilot|Co-pilot} commits, it adds its own name.
> Look at the end of this recorded commit. Co-authored-by,
> {Copilot|Co-pilot}.

> So the history already says an agent was involved. Your description
> should not say less than your commits do.

## Scene 5: The words are yours
visual: slide
layout: cards
title: Read the draft against the diff
bullets:
- Keep | Claims you checked. The command. The number.
- Cut | "This PR aims to". Comprehensive. Robust. A list of every file.

> {Copilot|Co-pilot} will draft the description. Read the draft against the
> diff. Keep the claims you checked.

> Cut the filler. This pull request aims to. Comprehensive. Robust. And cut
> the list of every file. That is the diff, slower.

## Scene 6: Your turn
visual: slide
title: Your turn: Lab 10
bullets:
- Write the pull request for your Lab 05 fix
- Let Copilot draft. Then edit
- Every sentence: could a reviewer check it?

> Your turn. Write the pull request for the fix from lab five.

> Let {Copilot|Co-pilot} draft it. Then edit.

> And for every sentence, ask. Could a reviewer check this? Next, skills and
> custom agents.
