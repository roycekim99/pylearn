# Performance

Fast Python is mostly about not doing unnecessary work, and you cannot know
what is unnecessary until you measure. This chapter is ordered the way real
optimisation goes: measure, profile, pick the right data structure, fix the
algorithm, then (rarely) tune for the interpreter or leave pure Python.

Goals:
- time code correctly with `timeit` and `perf_counter` (repeat, take min)
- find the hot spot with `cProfile`/`pstats` and the memory hog with `tracemalloc`
- know which built-in structure makes an operation O(1) instead of O(n)
- recognise quadratic patterns on sight and replace them
- read bytecode with `dis` and know what the 3.11+ interpreter does for you
- know when numpy, ctypes, multiprocessing, Cython or Rust is the answer,
  and the rule that comes first: measure, then optimise the hot 3%

Read in order: `01_measuring_first.py`, `02_profiling.py`,
`03_data_structure_choices.py`, `04_algorithmic_wins.py`,
`05_interpreter_level.py`, `06_when_to_leave_pure_python.py`.

Every demo here is scaled to finish in well under two seconds. Scale the
numbers up yourself to feel the difference on your machine.

Prerequisites: chapters 03 (collections), 10 (generators), 11 (functools).
