# OOP: classes, dunders, properties, dataclasses, ABCs

Python classes are thin: a namespace, a constructor convention and a set of
hook methods (the "dunders") that let your objects plug into the language's
own syntax. This chapter builds that up from `class` and `self` to
dataclasses and abstract base classes, with the classic traps shown live
(shared mutable class attributes, `__eq__` without `__hash__`, the diamond,
subclassing `list`).

You should already know functions (04), collections (03) and exceptions (07).

Goals:
- tell instance attributes from class attributes and know when each is looked up
- implement `__repr__`, `__eq__`/`__hash__`, `__len__`/`__getitem__`, `__add__`, `__call__`
- use `@property` for validation and computed values; know what `__slots__` buys
- read an MRO, use `super()` cooperatively, and prefer composition when it fits
- write a `@dataclass` with defaults, `frozen`, `order`, `__post_init__`
- choose between `abc.ABC`, `typing.Protocol` and plain duck typing

Read in order: `01_classes_and_instances.py`, `02_dunder_methods.py`,
`03_properties_and_encapsulation.py`, `04_inheritance_and_super.py`,
`05_dataclasses.py`, `06_abcs_and_protocols.py`. Solutions in `_solutions.md`.
