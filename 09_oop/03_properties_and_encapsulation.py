"""
Properties, privacy by convention, __slots__

Python has no `private` keyword. It has conventions (`_name`), one piece of
name mangling (`__name`), and `@property`, which lets you start with plain
attributes and add validation or computation later WITHOUT changing the
callers. This lesson covers all of that plus `__slots__` (less memory, no
surprise attributes) and read-only patterns. You should know lesson 01. In
real code, properties keep `obj.celsius = 500` from silently corrupting
state, and expose derived values without `get_` noise.
"""

import sys
from types import MappingProxyType

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. public, _protected, __private
# ===========================================================================
section("1. public, _protected, __private")


class Vault:
    def __init__(self):
        self.label = "backups"        # public: part of the API
        self._attempts = 0            # one underscore: "internal, touch at your own risk"
        self.__key = "s3cret"         # two underscores: NAME MANGLED to _Vault__key

    def unlock(self, key):
        self._attempts += 1
        return key == self.__key      # inside the class, __key works normally


v = Vault()
demo("v.label, v._attempts")          # _attempts is reachable; convention says don't
demo("v.__key")                       # AttributeError: the name does not exist as written
demo("v._Vault__key")                 # mangled name: still reachable, just awkward
demo("list(vars(v))")
note("Mangling exists to avoid CLASHES between a base class and a subclass",
     "that both want an attribute called __x — not for secrecy. Default to",
     "a single underscore for 'internal'.")

# ===========================================================================
# 2. @property: a method that looks like an attribute
# ===========================================================================
section("2. @property: a method that looks like an attribute")


class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius        # goes through the setter below -> validated!

    @property
    def celsius(self):                # the GETTER: obj.celsius
        return self._celsius

    @celsius.setter
    def celsius(self, value):         # the SETTER: obj.celsius = value
        if value < -273.15:
            raise ValueError(f"{value} is below absolute zero")
        self._celsius = float(value)

    @celsius.deleter
    def celsius(self):                # the DELETER: del obj.celsius (rarely needed)
        print("    (celsius reset)")
        self._celsius = 0.0

    @property
    def fahrenheit(self):             # COMPUTED, read-only (no setter): always in sync
        return self._celsius * 9 / 5 + 32


t = Temperature(21)
demo("t.celsius, t.fahrenheit")       # no parentheses: it reads like data
t.celsius = 30
demo("t.fahrenheit")
# demo() needs an expression, so assignments below are spelled with setattr:
demo("setattr(t, 'celsius', -300)")   # same as t.celsius = -300 -> validated
demo("setattr(t, 'fahrenheit', 100)") # no setter -> AttributeError
del t.celsius
demo("t.celsius")
demo("type(Temperature.celsius)")     # on the CLASS it is a property object (a descriptor)
note("Start with plain attributes. Switch to a property when you need",
     "validation or computation — callers never change. That is the point.",
     "For an expensive computed value, functools.cached_property stores the",
     "result in the instance after the first access.")

# ===========================================================================
# 3. __slots__: fixed attributes, less memory
# ===========================================================================
section("3. __slots__: fixed attributes, less memory")


class PointDict:
    def __init__(self, x, y):
        self.x, self.y = x, y


class PointSlots:
    __slots__ = ("x", "y")            # no per-instance __dict__; attributes live in fixed slots

    def __init__(self, x, y):
        self.x, self.y = x, y


pd, ps = PointDict(1, 2), PointSlots(1, 2)
demo("sys.getsizeof(pd) + sys.getsizeof(vars(pd))")   # object + its dict
demo("sys.getsizeof(ps)")
demo("setattr(ps, 'z', 3)")           # AttributeError: typo-proof
demo("setattr(pd, 'z', 3)")           # silently creates an attribute (so would a typo)
demo("hasattr(ps, '__dict__')")
note("Use __slots__ for classes you create by the million (points, records,",
     "tree nodes). Costs: no dynamic attributes, and subclasses must declare",
     "__slots__ too or they get a __dict__ back. dataclass(slots=True) does it for you.")

# ===========================================================================
# 4. Read-only patterns
# ===========================================================================
section("4. Read-only patterns")


# (a) property without setter — fahrenheit above.
# (b) expose an immutable VIEW of internal mutable state:
class Config:
    def __init__(self, **values):
        self._values = dict(values)

    @property
    def values(self):
        return MappingProxyType(self._values)   # live, read-only window


cfg = Config(host="storage-01", port=22)
demo("cfg.values['host']")
demo("cfg.values['port'] = 2222")   # TypeError: a mappingproxy is read-only
demo("dict(cfg.values)")              # want a mutable copy? make one explicitly
note("(c) frozen dataclasses and NamedTuple (lesson 05) make the WHOLE object",
     "read-only. (d) return tuple(self._items) instead of the list itself.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

class Celsius:
    """Temperature with validation and a two-way Fahrenheit view."""

    def __init__(self, value: float):
        self.value = value            # must go through the property setter

    @property
    def value(self) -> float:
        todo()

    @value.setter
    def value(self, v: float) -> None:
        todo()                        # reject v < -273.15 with ValueError; store as float

    @property
    def fahrenheit(self) -> float:
        todo()                        # value * 9/5 + 32

    @fahrenheit.setter
    def fahrenheit(self, f: float) -> None:
        todo()                        # convert back and assign via self.value (so validation runs)


def ex_to_f(c: float) -> float:
    """Celsius(c).fahrenheit. ex_to_f(100) -> 212.0."""
    todo()


def ex_set_f(f: float):
    """Create Celsius(0), set .fahrenheit = f, return .value. ex_set_f(32) -> 0.0.
    Edge: ex_set_f(-1000) must hit the ValueError; catch it and return the
    string 'rejected' in that case."""
    todo()


class Account:
    """__slots__ class with a read-only balance and a deposit() method."""
    __slots__ = ("owner", "_balance")

    def __init__(self, owner: str):
        todo()                        # set owner, start _balance at 0

    @property
    def balance(self) -> int:
        todo()

    def deposit(self, amount: int) -> None:
        todo()                        # amount must be > 0 else ValueError


def ex_account_probe() -> tuple:
    """
    Create Account("admin"), deposit 50, then try THREE things and record
    whether each raised:  a.balance = 100  (AttributeError: no setter),
    a.nickname = "r"  (AttributeError: slots), a.deposit(-5)  (ValueError).
    Return (a.balance, raised1, raised2, raised3) -> (50, True, True, True).
    """
    todo()


def ex_mangled(cls_name: str, attr: str) -> str:
    """
    Return the name Python stores `attr` under inside class `cls_name`.
    Only names with 2+ leading underscores and NOT ending in 2 underscores
    are mangled; leading underscores of the class name are stripped.
    ex_mangled("Vault", "__key") -> "_Vault__key";
    ex_mangled("_Vault", "__key") -> "_Vault__key";
    ex_mangled("Vault", "__init__") -> "__init__"; ("Vault", "_x") -> "_x".
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("to_f boiling", ex_to_f, 212.0, 100)
check("set_f freezing", ex_set_f, 0.0, 32)
check("set_f rejects", ex_set_f, "rejected", -1000)
check("account_probe", ex_account_probe, (50, True, True, True))
check("mangled plain", ex_mangled, "_Vault__key", "Vault", "__key")
check("mangled class underscore", ex_mangled, "_Vault__key", "_Vault", "__key")
check("mangled dunder untouched", ex_mangled, "__init__", "Vault", "__init__")
check("mangled single", ex_mangled, "_x", "Vault", "_x")

summary()
