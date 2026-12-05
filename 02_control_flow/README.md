# Control flow

Programs make decisions and repeat things. This chapter covers every tool
Python gives you for that: `if`/`elif`/`else`, `while`, `for`, the `match`
statement, and the small idioms (`:=`, early return, loop `else`) that keep
real code flat and readable.

Goals:
- write conditions that read like English and know what counts as "truthy"
- choose `while` vs `for`, and use `break`/`continue`/`else` deliberately
- loop over lists, strings, dicts with `enumerate`, `zip`, `reversed`, `sorted`
- destructure data with `match` (3.10+) instead of towers of `if isinstance`
- replace flag variables and nested `if`s with guard clauses and the walrus

Read in order: `01_if_elif_else.py`, `02_while_loops.py`, `03_for_loops.py`,
`04_match_statement.py`, `05_walrus_and_flow_idioms.py`.
Stuck? `_solutions.md` has worked answers — try for 15 minutes first.
