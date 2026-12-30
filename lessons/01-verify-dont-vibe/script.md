# Video script: Verify, don't vibe: how this course works

Target length: about 3 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Verify, don't vibe
bullets:
- GitHub Copilot for engineers. How this course works.

> {GitHub Copilot|GitHub Co-pilot} can change your code faster than you can
> read the change. Your name is still on the commit. This course is about the
> part that is still your job. Knowing the result is right.

## Scene 2: Three places
visual: slide
layout: cards
title: One Copilot, three places
bullets:
- Your editor | Agent mode in VS Code | Every plan
- Your terminal | Copilot CLI | Every plan
- GitHub | Cloud agent and code review | Not on Copilot Free

> {Copilot|Co-pilot} is not one program. It is the same kind of agent, in
> three places.

> In your editor, as agent mode. In your terminal, as the {CLI|C L I}.

> And on GitHub itself, where it can take an issue and come back with a pull
> request. The instructions you write for one are read by the others. So the
> method carries.

## Scene 3: How a lesson works
visual: slide
layout: steps
title: Watch, do, check
bullets:
- A short video
- A lab on code you didn't write
- A check Copilot never saw

> Every lesson has three parts. A short video, like this one.

> Then a lab, on real code. Not a new app from an empty folder. A small
> project with tests, old code, and problems nobody has found yet.

> Then a check. It runs cases that are not in the lab folder. Copilot never
> saw them. It prints pass, or not yet.

## Scene 4: Set up
visual: terminal
focus: 1-2 | 3-4 | 5-9
code:
```
$ git clone https://github.com/thejesh23/copilot-for-engineers
$ cd copilot-for-engineers
$ uv run pytest -q practice
42 passed in 0.03s
$ uv run tools/lab.py status
02  first-fix                    · not started
03  read-the-code                · not started
04  what-copilot-cant-see        · not started
… 14 more lines
```

> Set up takes a few minutes. Clone the course repository.

> Run the tests of the practice project. Forty-two passed.

> Then list the labs. Seventeen of them, numbered like the lessons. None
> started yet.

## Scene 5: What you need
visual: slide
title: What you need
bullets:
- Copilot Free is enough for every graded lab
- git, and uv
- Copilot CLI, or VS Code, or both

> What do you need? A GitHub account with {Copilot|Co-pilot}. The free plan is
> enough for every graded lab.

> You need git, and the tool {uv|U V}, which installs Python for you.

> And you need a place to run {Copilot|Co-pilot}. The videos use the terminal,
> and the labs were built there. Each lesson also says where the same thing
> is in {VS Code|V S Code}.

## Scene 6: What is real
visual: slide
title: What you see is real
bullets:
- Copilot on screen is a recorded run
- Every transcript is in the repository
- Scripts drafted with AI, reviewed by the instructor

> One promise. When a video shows {Copilot|Co-pilot} working, that is a real
> run. It was recorded, and the transcript is in the repository.

> It is shortened, and never reworded. You will see runs that went well, and
> runs that went wrong.

> The scripts were drafted with an {AI|A I} agent and reviewed by the
> instructor. The voice you hear is synthetic.

## Scene 7: Your turn
visual: slide
title: Your turn: set up
bullets:
- Clone, and run the tests
- Install Copilot CLI, or open VS Code
- Sign in

> Your turn. Clone the repository, and run the tests.

> Install the {CLI|C L I}, or open the practice folder in your editor.

> Sign in. Lesson two is next, with your first fix in code you didn't
> write.
