# Video script: What changed: checked against Copilot CLI 1.0.129

Target length: about 2 minutes.

## Scene 1: Title
visual: slide
layout: title
title: What changed
bullets:
- Checked against Copilot CLI 1.0.129 on 30 December 2026.

> {Copilot|Co-pilot} changes every week. A course about it goes stale
> quickly. This last lesson is replaced every fifteen days. It says what the
> course was checked against, and what moved.

## Scene 2: How it is checked
visual: terminal
focus: 1 | 2-6
notes:
- 27 facts checked against the CLI's own help
- 26 against GitHub's documentation
code:
```
$ uv run tools/freshness.py
- Course last checked against Copilot CLI 1.0.129 on 2026-12-30
- Installed here: 1.0.129
- Latest release: 1.0.129
- Facts checked: 53, changed: 0
Every fact still matches its source.
```

> Every claim that a release could make false is listed in one file, with
> its source. A script checks them all.

> This edition. Fifty-three facts. Twenty-seven against the command's own
> help. Twenty-six against the documentation. All of them matched.

## Scene 3: What the course got wrong
visual: slide
title: What a review found, and this edition fixed
bullets:
- A bash-only hook does run on Windows, in bash
- Each place has its own MCP configuration
- Copilot Student has the cloud agent too
- The recordings' costs were mislabelled

> Before this edition, three independent reviewers went through the whole
> course, and found mistakes. A hook with only a bash command does run on
> Windows. An earlier lesson said it did not.

> Each place has its own {MCP|M C P} configuration. On GitHub, it lives in
> the repository's settings.

> The cloud agent is in {Copilot|Co-pilot} Student too, not only in the
> paid plans.

> And the recordings gave a request count as their cost. The real numbers
> are in every file now. Under one credit for each lab run.

## Scene 4: What a new run taught
visual: terminal
file: recordings/lab08-the-bill.txt
focus: 1-3 | 4-7
notes:
- A named light model
- The same question, with the model left to the automatic choice
code:
```
$ copilot -p "What does waybill/money.py do? Answer in one sentence." --model=gpt-6-luna
…
AI Credits 0.16 (10s)
…
$ copilot -p "What does waybill/money.py do? Answer in one sentence."
…
AI Credits 7.64 (4s)
```

> One new run changed lesson eight. One question, on a light model. A sixth
> of a credit.

> The same question, with the model left to the automatic choice. Seven
> point six credits. The model decides most of what a session costs. So
> look at slash usage.

## Scene 5: Then and now
visual: slide
layout: cards
title: If you learned Copilot a while ago
bullets:
- Premium requests | Now AI credits: tokens, priced by model
- The coding agent | Now the cloud agent
- A paid CLI | Now in every plan
- "Be careful" | Now hooks enforce

> If you learned {Copilot|Co-pilot} a while ago. Premium requests are now
> {AI|A I} credits. You pay for tokens, by model.

> The coding agent is now the cloud agent.

> The command line agent is in every plan, the free one too.

> And where you once wrote, be careful, in a file, a hook can now enforce
> it.

## Scene 6: Check your version
visual: terminal
focus: 1-2 | 3
code:
```
$ copilot --version
GitHub Copilot CLI 1.0.129.
$ copilot update
```

> Check your own version. If it is newer than this lesson, some screens will
> differ. Your screen is right.

> Update when you like. Inside a session, {/changelog|slash changelog} says
> what each version changed. Thank you for taking this course. Verify. Don't
> vibe.
