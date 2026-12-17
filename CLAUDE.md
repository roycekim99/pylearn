# pylearn

A Python learning curriculum by Royce Kim: numbered chapter
folders of small runnable lesson files, each ending in exercises and a scoreboard.
Chapters can also hold interview problems in `problems/`, with worked solutions
in `solutions/`.
No dependencies below chapter 38 (38 and up use optional packages), Python 3.12+.

## Before writing or changing a lesson

- Read `STYLE.md` and follow it exactly. `01_basics` is the reference chapter.
- Read `README.md` for the chapter map and `toolkit.py` for the helpers
  (`section`, `note`, `demo`, `todo`, `check`, `summary`, `exercises_block`).
- `learn.py` is the runner. It picks up any `NN_name/NN_name.py` automatically.

## Checks before calling work done

```
PYTHONPATH=. python3 NN_chapter/01_x.py   # exit 0, ends with the exercises box
python3 learn.py NN                       # titles render
python3 learn.py progress                 # whole course still lists
python3.12 -m unittest -v                 # worked solutions pass, problem counts hold
```

## Known gaps

- Chapter 07 has 2 lessons, chapter 09 has 4 of 6, chapter 20 has 1.

## Git

- Public copy: https://github.com/roycekim99/pylearn (branch `main`).
- Never commit solved exercises over the `todo()` bodies; solutions go in `_solutions.md`
  (lessons) or the chapter's `solutions/` folder (problems).
