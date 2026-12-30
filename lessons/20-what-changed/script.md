# Video script: What changed: checked against Copilot CLI 1.0.117

Target length: about 2 minutes.

## Scene 1: Title
visual: slide
layout: title
title: What changed
bullets:
- Checked against Copilot CLI 1.0.117 on 30 November 2026.

> {Copilot|Co-pilot} changes every week. A course about it goes stale
> quickly. This last lesson is replaced every fifteen days. It says what the
> course was checked against, and what moved.

## Scene 2: How it is checked
visual: terminal
focus: 1 | 2-6
notes:
- 19 facts checked against the CLI's own help
- 23 against GitHub's documentation
code:
```
$ uv run tools/freshness.py
- Course last checked against Copilot CLI 1.0.117 on 2026-11-30
- Installed here: 1.0.117
- Latest release: 1.0.117
- Facts checked: 42, changed: 0
Every fact still matches its source.
```

> Every claim that a release could make false is listed in one file, with
> its source. A script checks them all.

> This edition. Forty-two facts. Nineteen against the command's own help.
> Twenty-three against the documentation. All matched.

## Scene 3: What the recordings taught
visual: slide
title: What recording taught this course
bullets:
- The smallest credit limit is 30
- Automatic model selection can fail. Run it again
- Copilot reads whatever is in reach

> Recording real runs corrected the course three times. The smallest credit
> limit is thirty. A lab had asked for less.

> Automatic model selection failed for some prompts, on {Copilot's|Co-pilot's}
> side. If you see that, run it again.

> And {Copilot|Co-pilot} reads whatever is in reach. Two labs were rearranged
> because it found files it was not meant to.

## Scene 4: Then and now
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

## Scene 5: Check your version
visual: terminal
focus: 1-2 | 3
code:
```
$ copilot --version
GitHub Copilot CLI 1.0.117.
$ copilot update
```

> Check your own version. If it is newer than this lesson, some screens will
> differ. Your screen is right.

> Update when you like. Inside a session, {/changelog|slash changelog} says what each
> version changed. Thank you for taking this course. Verify. Don't vibe.
