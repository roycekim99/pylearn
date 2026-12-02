# pylearn — learn Python by running it

A single project, organised as numbered **chapters**. Each chapter is a folder of
small runnable lesson files. You read a file, run it, watch what it prints,
change something, run it again. Every lesson ends with exercises you solve
*in the same file*, and a scoreboard tells you when you're done.

No notebooks, no videos, no dependencies. Just Python 3.12+ and a text editor.

## Quick start

```bash
cd ~/pylearn
python3 learn.py            # list chapters
python3 learn.py 01         # list lessons in chapter 01
python3 learn.py 01 1       # run lesson 1 — read 01_basics/01_hello_variables.py alongside it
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
2. Run it. Match each printed line to the code that produced it.
3. Break it. Change a value, add a `demo("...")`, re-run. Curiosity is the point.
4. Scroll to `EXERCISES`. Replace each `todo()` with your code. Re-run until the
   scoreboard says all passing.
5. Stuck? Some chapters have `_solutions.md`. Try for 15 minutes first.

## The map

| Chapter | Theme | You'll be able to… |
|---|---|---|
| 00 | Start here | run lessons, read the runner, know the tools |
| 01 | Basics | variables, numbers, strings, input/output |
| 02 | Control flow | if/elif, loops, `match`, loop `else` |
| 03 | Collections | list/tuple/dict/set, slicing, comprehensions, unpacking |
| 04 | Functions | args/kwargs, scope, closures, lambdas, recursion |
| 05 | Strings & text | methods, formatting, regex, bytes vs str |
| 06 | Files & I/O | pathlib, json, csv, `with`, encodings |
| 07 | Errors | exceptions, custom errors, EAFP, tracebacks |
| 08 | Modules & packages | imports, `__main__`, venv, pip, pyproject |
| 09 | OOP | classes, dunders, properties, dataclasses, ABCs |
| 10 | Iterators & generators | the iterator protocol, `yield`, lazy pipelines |
| 11 | Functional tools | map/filter, functools, partial, caching |
| 12 | Decorators & context managers | write your own, with arguments, stacking |
| 13 | Typing | hints, generics, Protocol, TypedDict, mypy |
| 14 | Stdlib tour | collections, itertools, datetime, enum, logging, argparse |
| 15 | Testing | pytest, doctest, mocking, test design |
| 16 | Concurrency | threads, processes, asyncio, the GIL |
| 17 | Metaprogramming | descriptors, metaclasses, introspection, `__getattr__` |
| 18 | Performance | timeit, cProfile, memory, when to reach for C |
| 19 | Idioms & hacks | the tricks experienced Pythonistas actually use |
| 20 | Capstone | build a small homelab monitor CLI, step by step |

Chapters 00–08 are the foundation. 09–13 make you fluent. 14–19 make you
dangerous. 20 proves it.

## Contributing lessons to yourself

Want to add a lesson on something you just learned? Follow `STYLE.md` and drop a
new `NN_name.py` into the right chapter. The runner picks it up automatically.
