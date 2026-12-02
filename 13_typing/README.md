# Typing

Type hints are optional annotations that Python itself ignores at runtime
but editors and static checkers (mypy, pyright) read to catch bugs before
you run anything. This chapter teaches you to write hints that are precise
without being painful: builtin generics, `X | None`, generics with the
3.12 `def f[T]` syntax, `Protocol` for duck typing, `TypedDict`/`Literal`
for data shapes, and what a checker actually does with all of it.

Goals:
- annotate parameters, returns and variables, and prove hints are not enforced
- write generic functions and classes with `[T]`, bounds and constraints
- describe duck types with `Protocol` and choose `Iterable`/`Sequence` over `list`
- shape dict data with `TypedDict`, restrict values with `Literal`, use `overload`
- know what mypy/pyright would say, and use `get_type_hints`, `cast`, `TYPE_CHECKING`

Read in order: `01_hints_basics.py`, `02_generics_and_typevar.py`,
`03_protocols_and_structural_typing.py`, `04_typeddict_literal_overload.py`,
`05_type_checkers_and_runtime.py`.

You should already know classes and dataclasses (Chapter 09) and ABCs. No
checker needs to be installed to run these lessons; lesson 05 prints the
commands you would run if you install one.
