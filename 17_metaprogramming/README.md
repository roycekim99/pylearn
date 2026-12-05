# Metaprogramming

Code that inspects, builds, or rewrites other code. Everything here is
ordinary Python that happens to operate on functions, classes and modules
instead of numbers and strings. You already met half of it: `toolkit.demo()`
reads the caller's frame, `@property` is a descriptor, `dataclass` writes
methods for you. This chapter shows you the machinery so those stop being
magic.

Goals:
- inspect any object at runtime: `type`, `getattr`, `vars`, `dir`, `inspect`
- intercept attribute access with `__getattr__`, `__getattribute__`, `__setattr__`
- write descriptors and understand why `property`/`classmethod` are descriptors
- create classes dynamically, use `__init_subclass__`, and know when a
  metaclass is (rarely) justified
- parse and rewrite code with `ast`; use `eval`/`exec` safely or not at all
- monkeypatch, reload, and write a tiny import hook

Read in order: `01_introspection.py`, `02_attribute_access_hooks.py`,
`03_descriptors.py`, `04_class_creation_and_metaclasses.py`,
`05_dynamic_code.py`, `06_import_hooks_and_monkeypatching.py`.

Prerequisites: chapters 09 (OOP), 12 (decorators) and 08 (modules).
