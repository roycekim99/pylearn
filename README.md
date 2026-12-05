# pylearn: learn Python by running it

pylearn is a Python course made of small files you run on your own computer. It is for anyone who wants to learn Python by typing and trying things, including if you have never used a terminal.

The course is split into numbered chapters. Each chapter is a folder of lesson files. You read a file, run it, watch what it prints, change something and run it again. Every lesson ends with exercises you solve in the same file, and a scoreboard tells you when you are done.

You need Python 3.12 or newer and a text editor. There is nothing else to install for the course itself. Some chapters are still being written, and the map below marks them.

## How to start

If you are new to this, or on a new computer, follow the setup guide: [`00_start_here/SETUP.md`](00_start_here/SETUP.md). It takes a Mac or Windows computer from nothing to Python, VS Code and your first lesson. After that, [`00_start_here/AI_INSTRUCTOR.md`](00_start_here/AI_INSTRUCTOR.md) shows you how to set up Claude in VS Code as your instructor, which is optional and needs a paid account.

If you already have Python, get the course and run your first lesson, which checks your setup:

```bash
git clone https://github.com/roycekim99/pylearn.git
cd pylearn
python3 learn.py 00 1
```

On Windows, type `python` or `py` where you see `python3`.

> **Python version matters.** The lessons use 3.12+ syntax. `learn.py` will
> re-launch itself under `python3.12`/`python3.13` if your default `python3` is
> older, and both the runner and `toolkit.py` stop with a clear message if no
> supported interpreter is found. On macOS: `brew install python@3.13`.

## Commands

Run these from inside the `pylearn` folder:

```bash
python3 learn.py            # list chapters
python3 learn.py 01         # list lessons in chapter 01
python3 learn.py 01 1       # run lesson 1, then read 01_basics/01_hello_variables.py alongside it
python3 learn.py 01 all     # run every lesson in the chapter
python3 learn.py next       # jump to the first lesson with unsolved exercises
python3 learn.py progress   # scoreboard for the whole course
```

To run a lesson file directly (without the runner) do it from this folder:

```bash
PYTHONPATH=. python3 03_collections/02_dicts.py
```

## How to work a lesson

1. Open the `.py` file in your editor and read it top to bottom. The comments
   are the textbook.
2. Run it. Match each printed line to the code that produced it. Lines that
   start with `>` are the lesson's own statements, echoed as they run, so the
   output reads like a transcript (`PYLEARN_ECHO=0` turns that off).
3. Break it. Change a value, add a `demo("...")`, re-run. Curiosity is the point.
4. Scroll to `EXERCISES`. Replace each `todo()` with your code. Re-run until the
   scoreboard says all passing.
5. Stuck? Some chapters have `_solutions.md`. Try for 15 minutes first.

## The map

| Chapter | Theme | You will be able to |
|---|---|---|
| 00 | Start here | set up your computer, run lessons, read the runner, know the tools |
| 01 | Basics | variables, numbers, strings, input/output |
| 02 | Control flow | if/elif, loops, `match`, loop `else` |
| 03 | Collections | list/tuple/dict/set, slicing, comprehensions, unpacking |
| 04 | Functions | args/kwargs, scope, closures, lambdas, recursion |
| 05 | Strings & text | methods, formatting, regex, bytes vs str |
| 06 | Files & I/O | pathlib, json, csv, `with`, encodings |
| 07 | Errors | exceptions, custom errors, EAFP, tracebacks *(2 lessons so far)* |
| 08 | Modules & packages | imports, `__main__`, venv, pip, pyproject |
| 09 | OOP | classes, dunders, properties, dataclasses, ABCs *(4 of 6 lessons written)* |
| 10 | Iterators & generators | the iterator protocol, `yield`, lazy pipelines *(not yet written)* |
| 11 | Functional tools | map/filter, functools, partial, caching |
| 12 | Decorators & context managers | write your own, with arguments, stacking |
| 13 | Typing | hints, generics, Protocol, TypedDict, mypy |
| 14 | Stdlib tour | collections, itertools, datetime, enum, logging, argparse |
| 15 | Testing | pytest, doctest, mocking, test design |
| 16 | Concurrency | threads, processes, asyncio, the GIL *(not yet written)* |
| 17 | Metaprogramming | descriptors, metaclasses, introspection, `__getattr__` |
| 18 | Performance | timeit, cProfile, memory, when to reach for C |
| 19 | Idioms & hacks | the tricks experienced Pythonistas actually use *(not yet written)* |
| 20 | Capstone | build a small server monitor CLI, step by step *(1 lesson written)* |

Chapters 00 to 08 are the basics. Do them in order. After that, pick the chapters
you need. Chapter 20 is a project that uses what you learned.

## Adding your own lessons

Want to add a lesson on something you just learned? Follow `STYLE.md` and drop a
new `NN_name.py` into the right chapter. The runner picks it up automatically.

## License

The course is under the MIT license. You can use, change and share it as long as you keep the copyright notice. The full text is in [`LICENSE`](LICENSE).
