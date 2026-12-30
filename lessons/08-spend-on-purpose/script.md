# Video script: Change a default, on purpose

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Change a default, on purpose
bullets:
- Permissions, models and AI credits.

> The fourth reason a session goes wrong. A default cost more than the task
> was worth. Too many prompts. Too big a model. Too long a conversation.

## Scene 2: How much to be asked
visual: slide
layout: cards
title: How much do you want to be asked?
bullets:
- Manual | Asks before edits and commands. You answer each one.
- Assisted | A model judges each request. The risky ones come to you.
- Allow all | No questions. No oversight of each action.

> By default, {Copilot|Co-pilot} asks before it edits a file, or runs a
> command that could change something.

> In assisted mode, a second model judges each request. The safe ones run.
> The risky ones still come to you.

> And allow all means no questions. Deny rules and hooks still hold, and so
> do the rules of your organization.

## Scene 3: The smallest change
visual: terminal
focus: 1-3 | 4-6 | 7-9
notes:
- This is the help of the installed version
- The second answer is the one to learn
- One command, one repository
code:
```
$ copilot help permissions
Approval prompt:
  Yes                                      Allow this request once.
  Yes, and don't ask again for <command> in this repo (or in this directory)
                                           Saved for that repository or directory in
                                           ~/.copilot/permissions-config.json.
  …
  No, and tell Copilot what to do differently
                                           Deny, optionally with instructions.
```

> Tired of approving the test command? Read the help. An approval prompt has
> more than yes and no.

> Yes, and don't ask again, for this command, in this repository. That is
> the smallest change. One command, one repository. Not everything,
> everywhere.

> And no comes with a sentence. Tell it what to do differently. That
> sentence steers the session.

## Scene 4: How far to let it go
visual: slide
layout: steps
title: Shift+Tab: three modes
bullets:
- Interactive: it works, then waits
- Plan: questions and a plan, before any edit
- Autopilot: it keeps going

> Shift and Tab cycles through three modes. Interactive. It works, then
> waits for you.

> Plan. It asks questions, and writes a plan, before it edits anything.

> And autopilot. It keeps going, step after step, without you. Give that one
> a spending limit.

## Scene 5: The limit
visual: terminal
file: recordings/lab08-credit-limit.txt
focus: 1 | 2
code:
```
$ copilot -p "Add docstrings" --max-ai-credits=15
error: Invalid value for --max-ai-credits: "15". Use at least 30 AI credits.
```

> The limit is a flag. Max {AI|A I} credits.

> And here is something a real run taught this course. Fifteen is refused.
> Thirty is the smallest limit it accepts. When a lesson and your screen
> disagree, your screen is right.

## Scene 6: What it costs
visual: terminal
file: recordings/lab08-the-bill.txt
focus: 1-4 | 5-8
code:
```
$ copilot -p "What does waybill/money.py do? Answer in one sentence." --model=gpt-6-luna
…
AI Credits 0.16 (10s)
Tokens     ↑ 78.2k (72.6k cached, 5.6k written) • ↓ 265 (60 reasoning)
…
$ copilot -p "What does waybill/money.py do? Answer in one sentence."
…
AI Credits 7.64 (4s)
Tokens     ↑ 81.0k (53.6k cached, 27.4k written) • ↓ 268
```

> Every run ends with the bill. One question, about one small file, on a
> light model. A sixth of a credit. And seventy-eight thousand tokens went
> in, for a file of twenty-three lines. Most of what you pay for is context.

> The same question again, with the model left to the automatic choice.
> Seven point six credits. Nearly fifty times the price, for the same
> sentence.

## Scene 7: Three habits
visual: slide
title: Three habits
bullets:
- A new session for a new task
- Say when to stop
- Match the model to the job

> Three habits. A new session, for a new task. A long thread sends its whole
> history, with every request.

> Say when to stop. Run the tests, and stop there.

> And match the model to the job. A lighter one for a rename. A reasoning
> one for the bug nobody understands.

## Scene 8: Your turn
visual: slide
title: Your turn: Lab 08
bullets:
- Ten situations
- One setting each
- Look it up: copilot help permissions

> Your turn. Ten situations. One setting each.

> If you are not sure, look it up. The help of the version on your machine
> is the authority. That is part one and part two. Next, working like an
> engineer.
