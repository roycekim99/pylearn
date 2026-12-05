# Decorators & context managers

Two syntaxes that look like magic and are not. A decorator is a function
that takes a function (or class) and returns a replacement; `@` is just a
shorthand for calling it. A context manager is any object with `__enter__`
and `__exit__`; `with` is just a shorthand for calling them around a block,
even when the block raises. Once you can write both from scratch, half of
the stdlib and most frameworks stop looking mysterious.

Goals:
- write a decorator by hand, then with `@`, forwarding `*args/**kwargs` and return values
- keep `__name__`/`__doc__`/signature intact with `functools.wraps`
- build decorators that take arguments, work with or without parentheses, and as classes
- decorate classes: registries, auto-added methods, and why `@dataclass` is one
- implement `__enter__`/`__exit__`, decide whether to swallow exceptions, and
  use `contextlib` (`@contextmanager`, `ExitStack`, `suppress`, `redirect_stdout`)

Read in order: `01_decorators_from_scratch.py`, `02_functools_wraps_and_metadata.py`,
`03_decorators_with_arguments.py`, `04_class_decorators_and_registries.py`,
`05_context_managers_from_scratch.py`, `06_contextlib.py`.

You should already have done Chapter 11 (closures, `partial`) and Chapter 07
(exceptions).
