"""
Inheritance, super() and the MRO; composition as the alternative

Subclassing lets one class reuse and specialise another. This lesson covers
overriding, `super()`, the Method Resolution Order (and the diamond that
makes it necessary), mixins, `isinstance`/`issubclass`, and why "is-a" is
often the wrong question: composition ("has-a") is shown side by side, with
the classic `class Stack(list)` trap. You should know lessons 01–02. Deep
inheritance trees are where bugs hide; knowing the MRO and when NOT to
inherit is the skill.
"""

import json

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Subclass, override, extend with super()
# ===========================================================================
section("1. Subclass, override, extend with super()")


class Service:
    def __init__(self, name, port):
        self.name, self.port = name, port

    def url(self):
        return f"http://{self.name}:{self.port}"

    def health(self):
        return f"{self.name}: ok"


class TLSService(Service):            # TLSService IS-A Service
    def __init__(self, name, port=443, cert="letsencrypt"):
        super().__init__(name, port)  # run the parent's __init__ on THIS object
        self.cert = cert              # then add our own state

    def url(self):                    # override: replaces the parent's version
        return f"https://{self.name}:{self.port}"

    def health(self):                 # extend: call the parent's, then add to it
        return super().health() + f" (cert: {self.cert})"


web = TLSService("gitea")
demo("web.url()")
demo("web.health()")
demo("[c.__name__ for c in TLSService.__mro__]")  # the order attribute lookup walks
note("super() means 'the NEXT class in the MRO after me', not 'my parent'.",
     "That distinction only matters with multiple inheritance — section 2.")

# ===========================================================================
# 2. Multiple inheritance and the diamond
# ===========================================================================
section("2. Multiple inheritance and the diamond")


class Base:
    def setup(self):
        print("    Base.setup")


class Logging(Base):
    def setup(self):
        print("    Logging.setup  -> super")
        super().setup()


class Metrics(Base):
    def setup(self):
        print("    Metrics.setup  -> super")
        super().setup()


class App(Logging, Metrics):          # the diamond: App -> Logging -> Metrics -> Base
    def setup(self):
        print("    App.setup      -> super")
        super().setup()


demo("[c.__name__ for c in App.__mro__]")
App().setup()                         # every setup runs exactly ONCE, Base last
note("C3 linearisation: each class before its parents, left-to-right order",
     "kept, every class once. Logging's super() is Metrics, NOT Base. That is",
     "why cooperative classes call super() even when the parent is object.")


def make_broken():
    class Broken(Metrics, Logging, App):  # App is a subclass of both -> no valid order
        pass


demo("make_broken()")                 # TypeError: Cannot create a consistent MRO

# ===========================================================================
# 3. Mixins: small classes that add one capability
# ===========================================================================
section("3. Mixins: small classes that add one capability")


class JSONMixin:
    """Adds to_json() to any class whose instance attributes are JSON-able."""
    def to_json(self):
        return json.dumps(vars(self), sort_keys=True)


class Reading(JSONMixin):             # mixins first, the "real" base last, by convention
    def __init__(self, host, temp):
        self.host, self.temp = host, temp


demo("Reading('storage-01', 41.5).to_json()")
note("A mixin has no __init__ and no state of its own; it is named for what",
     "it ADDS (Comparable, Serializable) and is never instantiated directly.")

# ===========================================================================
# 4. isinstance / issubclass, and a surprise
# ===========================================================================
section("4. isinstance / issubclass, and a surprise")

demo("isinstance(web, Service)")      # subclass instances count
demo("isinstance(web, (int, Service))")  # tuple = any of these
demo("issubclass(TLSService, Service), issubclass(Service, TLSService)")
demo("type(web) is Service")          # exact-type check: usually NOT what you want
demo("isinstance(True, int), True + True")   # bool is a subclass of int
note("Prefer isinstance over type(x) == T so subclasses keep working.",
     "Prefer neither when duck typing will do (lesson 06).")

# ===========================================================================
# 5. Composition over inheritance
# ===========================================================================
section("5. Composition over inheritance")


class BadStack(list):                 # "a stack IS-A list"? Watch what leaks through.
    def push(self, item):
        self.append(item)


s = BadStack()
s.push(1)
s.insert(0, 99)                       # the whole list API is still exposed
demo("s, s[0]")                       # random access to a 'stack' — not a stack


class Stack:                          # "a stack HAS-A list": expose only what you mean
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        return self._items.pop()

    def __len__(self):
        return len(self._items)


st = Stack()
st.push(1); st.push(2)
demo("st.pop(), len(st)")
demo("st.insert")                     # AttributeError: no leaked API
note("Inherit when the subclass truly IS the base type everywhere the base is",
     "used (Liskov). Compose when you want only some behaviour or the base's",
     "API is bigger than yours. Delegation is a few lines; a leaky subclass",
     "is a bug factory. Also: list.extend() does NOT call your append().")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

class Animal:
    def __init__(self, name: str):
        self.name = name

    def speak(self) -> str:
        return "..."

    def describe(self) -> str:
        return f"{self.name} says {self.speak()}"


class Dog(Animal):
    """Dog knows one trick. Reuse Animal.__init__ and describe() via super()."""

    def __init__(self, name: str, trick: str):
        todo()                        # super().__init__(name); self.trick = trick

    def speak(self) -> str:
        todo()                        # "Woof"

    def describe(self) -> str:
        todo()                        # Animal's describe + " and can {trick}"


def ex_dog(name: str, trick: str) -> str:
    """Dog(name, trick).describe(). ex_dog("Rex", "sit") -> "Rex says Woof and can sit"."""
    todo()


def ex_mro_names(cls: type) -> list[str]:
    """Class names in method resolution order, including object.
    ex_mro_names(App) -> ['App', 'Logging', 'Metrics', 'Base', 'object']."""
    todo()


class Serializable:
    """Mixin: to_dict() returns a COPY of the instance's attributes."""
    def to_dict(self) -> dict:
        todo()


class Event(Serializable):
    def __init__(self, host: str, level: str):
        self.host, self.level = host, level


def ex_event_dict(host: str, level: str) -> dict:
    """Event(host, level).to_dict() -> {"host": host, "level": level}."""
    todo()


class History:
    """Composition: wraps a list but exposes ONLY add(), last(n) and len()."""

    def __init__(self):
        todo()

    def add(self, item) -> None:
        todo()

    def last(self, n: int) -> list:
        todo()                        # most recent n, oldest first; n > len -> all

    def __len__(self) -> int:
        todo()


def ex_history(items: list, n: int) -> tuple[list, int, bool]:
    """
    Add every item to a History, then return (h.last(n), len(h),
    hasattr(h, "insert")). ex_history([1, 2, 3], 2) -> ([2, 3], 3, False).
    Edge: ex_history([1], 5) -> ([1], 1, False).
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("dog describe", ex_dog, "Rex says Woof and can sit", "Rex", "sit")
check("mro_names diamond", ex_mro_names, ["App", "Logging", "Metrics", "Base", "object"], App)
check("mro_names single", ex_mro_names, ["TLSService", "Service", "object"], TLSService)
check("event_dict", ex_event_dict, {"host": "storage-01", "level": "warn"}, "storage-01", "warn")
check("history", ex_history, ([2, 3], 3, False), [1, 2, 3], 2)
check("history short", ex_history, ([1], 1, False), [1], 5)

summary()
