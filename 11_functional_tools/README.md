# Functional tools

Functions in Python are ordinary objects: you can store them in dicts, pass
them around, build them on the fly and cache their results. This chapter is
the toolbox that falls out of that fact — `map`/`filter`, `functools`,
`operator`, closures — plus the discipline (purity, immutability) that makes
functional code pleasant to test.

Goals:
- replace an `if/elif` chain with a dict of functions (a *dispatch table*)
- know when `map`/`filter`/`reduce` beat a comprehension, and when they don't
- use `partial`, `lru_cache`, `singledispatch` and `cmp_to_key` from `functools`
- build function factories with closures and inspect what they captured
- write pure functions over immutable data and know why that makes tests easy

Read in order: `01_first_class_functions.py`, `02_map_filter_reduce.py`,
`03_functools_toolbox.py`, `04_closures_and_factories.py`,
`05_purity_and_immutability.py`.

You should already be comfortable with Chapter 04 (functions, `*args`,
scope) and Chapter 10 (generators).
