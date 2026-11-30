# Video script: Reading unfamiliar code: answers you can check

Target length: about 2 minutes.

## Scene 1: Title
visual: slide
layout: title
title: Reading unfamiliar code
bullets:
- Answers you can check.

> Most of an engineer's week is reading. {Copilot|Co-pilot} is fast at it.
> It is also confident when it is wrong. So ask for answers you can check.

## Scene 2: Three kinds of answer
visual: slide
layout: cards
title: How do you check it?
bullets:
- A file and a line | Open it.
- A command and its output | Run it.
- A docstring, repeated | A claim. Not evidence yet.

> An answer that names a file and a line, you open.

> An answer that names a command, you run.

> And an answer that repeats a comment or a docstring, you do not trust yet.
> A docstring is a claim.

## Scene 3: The question
visual: terminal
file: recordings/lab03-dead-code.txt
focus: 1 | 2-3
code:
```
> Nothing in this project has the line 'import tariff_v1'. Is waybill/legacy/tariff_v1.py …
● rg(tariff_v1)
  └ ./lab-03-answers.toml:12:# 3. Nothing in the project has the line "import tariff_v1".
```

> A real question, from lab three. Nothing imports this old file. Is it safe
> to delete? Check before you answer, show me the evidence, and change
> nothing.

> It searches for the name. One match, and it is only the lab's question.
> This is where a hurried reader stops, and deletes the file.

## Scene 4: Keep reading
visual: terminal
file: recordings/lab03-dead-code.txt
focus: 1-2 | 3-4
code:
```
● view(waybill/legacy/tariff_v1.py)
  └ """The 2019 flat tariff. Contract customers who never moved to bands are still quoted …
● view(waybill/cli.py)
  └ """Command line: python -m waybill quote --weight 1200 --to 560034""" …
● bash(.venv/bin/python -m pytest -q tests/test_cli.py -k old_contract_tariff)
  └ ✗ Permission denied because no interactive user response was available. Retry in an in …
```

> {Copilot|Co-pilot} keeps going. It reads the old file, and then the command
> line code.

> Then it wants to run the one test that would prove its answer. The run did
> not allow that command. Permission denied. That is the harness.

## Scene 5: The answer
visual: terminal
file: recordings/lab03-dead-code.txt
focus: 1 | 2-3
code:
```
● **No—`waybill/legacy/tariff_v1.py` is not safe to delete.** `waybill/cli.py:21` loads th …
  
  There’s no literal `import tariff_v1` line, but the dynamic import still depends on the …
```

> And the answer. No, it is not safe to delete. The command line loads it by
> a name that is built at run time. And it gives the file, and the line.
> Twenty-one.

> So you open line twenty-one, and you see it for yourself. Ten seconds. That
> is an answer you can check.

## Scene 6: Your turn
visual: slide
title: Your turn: Lab 03
bullets:
- Six questions about Waybill
- Check every answer before you write it down
- Two obvious answers are wrong

> Your turn. Lab three has six questions about the practice project.

> Ask {Copilot|Co-pilot}. Then check each answer yourself, before you write
> it down.

> Two of the obvious answers are wrong. Next, what to do when the answer is
> not in the code at all.
