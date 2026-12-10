# Collections

Python's built-in containers and the operations that make them pleasant:
lists, tuples, dicts, sets, the slicing mini-language, and comprehensions.
This is where "names vs objects" from chapter 00 turns into real bugs —
and real fixes.

Goals:
- pick the right container (ordered? mutable? unique? keyed?) without thinking
- mutate lists safely and know when you got a copy and when you got an alias
- unpack tuples (incl. `*rest` and nested) and use tuples as dict keys
- count, group and merge with dicts; use sets for membership and algebra
- write comprehensions that a reviewer would thank you for, and slice anything

Read in order: `01_lists.py`, `02_tuples_and_unpacking.py`, `03_dicts.py`,
`04_sets.py`, `05_comprehensions.py`, `06_slicing_deep_dive.py`.
Stuck? `_solutions.md` has worked answers — try for 15 minutes first.

Interview problems, after the lessons: contains_duplicate, two_sum,
group_anagrams, product_of_array_except_self, longest_consecutive_sequence.
Solve them in `problems/`, then run `python3 learn.py test 03 <name>`.
