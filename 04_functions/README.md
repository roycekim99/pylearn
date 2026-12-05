# Functions

Functions are how you name a piece of behaviour and reuse it. This chapter
goes from `def` to the parts people find mysterious: `*args`/`**kwargs`,
scope and closures (with the famous late-binding bug), lambdas and `key=`
functions, recursion, and a first look at type hints.

Goals:
- know the difference between returning and printing, and what `None` return means
- read any signature: positional-only `/`, keyword-only `*`, `*args`, `**kwargs`
- predict what a closure captures and avoid the mutable-default and late-binding traps
- pass functions around: `key=`, callbacks, functions that return functions
- write a recursive function with a correct base case and know when a loop is better

Read in order: `01_defining_and_calling.py`, `02_args_kwargs.py`,
`03_scope_and_closures.py`, `04_lambda_and_higher_order.py`, `05_recursion.py`,
`06_type_hints_intro.py`.
Stuck? `_solutions.md` has worked answers — try for 15 minutes first.
