# Idioms & hacks

Small things experienced Python programmers type without thinking. None of
them is a new feature to study for a week. Each one replaces five clumsy
lines with one clear line, and you will meet all of them in other people's
code.

This chapter only has what earlier chapters did not teach. The walrus and
flat control flow are in Chapter 02, comprehensions and `zip(*rows)` in
Chapter 03, dispatch tables and `lru_cache` in Chapter 11, and `pairwise`,
`batched` and `groupby` in Chapter 10.

The list:
- a private `object()` as "nothing was passed", and the `x or default` trap
- `default=` for `min`, `max` and `next`, and `x if x is not None else y`
- sorting by several keys, mixed directions, and putting `None` last
- `max(d, key=d.get)`, counting with `True`, and finding all the winners
- `__missing__`, a dict that builds its own tree, and set math on dict keys
- `iter(function, stop_value)`, `zip(*[it] * n)`, rotating lists and grids
- `reprlib`, `pprint`, number formats, `breakpoint()` and `python -m` tools
- `__debug__`, `assert` under `-O`, `...` as a value and `_` for throwaways

Read in order: `01_missing_values.py`, `02_sorting_and_picking.py`,
`03_dict_tricks.py`, `04_sequence_tricks.py`, `05_debugging_shortcuts.py`.

You should already have done Chapters 01 to 05 and Chapter 10.
