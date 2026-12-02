"""
Everything is an object; variables are names

The one idea that makes the rest of Python click. A variable is not a box
that holds a value. It is a name tag tied to an object that lives somewhere
in memory. Several names can point at the same object. Understanding this
explains mutation bugs, `is` vs `==`, default-argument surprises, and more.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

section("1. Assignment ties a name to an object")

# The object 42 is created, then the name `answer` is tied to it.
answer = 42
demo("answer")
demo("type(answer)")       # type() asks: what kind of object is this?
demo("id(answer)")         # id() is the object's identity (address, in CPython)

# Re-assigning does NOT change the object 42. It moves the name tag.
answer = "forty-two"
demo("type(answer)")
note("Python is *dynamically typed*: the NAME has no type, the OBJECT does.")

section("2. Two names, one object")

a = [1, 2, 3]
b = a                       # no copy happens here! b is a second tag on the same list
demo("a is b")              # `is` asks: same object?
demo("id(a) == id(b)")
b.append(4)                 # mutate THROUGH b ...
demo("a")                   # ... and a sees it, because it's the same list
note("This is the #1 source of beginner bugs. Lists, dicts, sets are mutable.")

# To get an independent copy, ask for one explicitly:
c = a.copy()                # or list(a), or a[:]
c.append(99)
demo("a")
demo("c")
demo("a == c, a is c")      # == compares VALUE, `is` compares IDENTITY

section("3. Immutable objects can't be changed, only replaced")

s = "jetson"
demo("s.upper()")           # returns a NEW string
demo("s")                   # original untouched
demo("s[0]")
demo("s[0] = 'J'")          # strings are immutable -> TypeError (caught by demo)
note("int, float, str, tuple, bool, None, frozenset are immutable.",
     "list, dict, set, and most user classes are mutable.")

section("4. Everything really means everything")

# Functions are objects. Modules are objects. Types are objects.
def shout(text):
    return text.upper() + "!"

demo("type(shout)")
demo("shout.__name__")      # objects have attributes, accessed with a dot
loud = shout                # tie another name to the same function object
demo("loud('hi')")

import math
demo("type(math)")
demo("type(type)")          # yes, even `type` is an object (of type `type`)

section("5. Explore any object")

demo("dir('abc')[-5:]")     # last five attribute names of a string object
demo("[n for n in dir([]) if not n.startswith('_')][:6]")
note("dir(obj) lists what obj can do. Names with __double_underscores__",
     "are 'dunder' methods — Python's own hooks. Chapter 09 explains them.")

exercises_block()


def ex_same_object(x, y) -> bool:
    """Return True only if x and y are the SAME object (not merely equal)."""
    todo()


def ex_safe_append(items: list, value) -> list:
    """
    Return a NEW list that is `items` plus `value` at the end, WITHOUT
    modifying `items`. ex_safe_append([1, 2], 3) -> [1, 2, 3], and the
    original [1, 2] must still be [1, 2] afterwards.
    """
    todo()


def ex_type_name(obj) -> str:
    """Return the name of obj's type as a string. ex_type_name(3.5) -> 'float'.
    Hint: type(obj) is an object; look at its __name__ attribute."""
    todo()


shared = [1, 2]
check("same_object: identical", ex_same_object, True, shared, shared)
check("same_object: equal but distinct", ex_same_object, False, [1, 2], [1, 2])

original = [1, 2]
check("safe_append returns new list", ex_safe_append, [1, 2, 3], original, 3)
check("safe_append left original alone", lambda: original, [1, 2])

check("type_name float", ex_type_name, "float", 3.5)
check("type_name list", ex_type_name, "list", [])

summary()
