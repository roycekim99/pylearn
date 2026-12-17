"""
Everything is an object; variables are names

The one idea that makes the rest of Python click. A variable is not a box
that holds a value. It is a name tag tied to an object that lives somewhere
in memory. Several names can point at the same object. Understanding this
explains mutation bugs, `is` vs `==`, default-argument surprises, and more.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Assignment ties a name to an object
# ===========================================================================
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

# ===========================================================================
# 2. Two names, one object
# ===========================================================================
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

# ===========================================================================
# 3. Immutable objects can't be changed, only replaced
# ===========================================================================
section("3. Immutable objects can't be changed, only replaced")

s = "app-01"
demo("s.upper()")           # returns a NEW string
demo("s")                   # original untouched
demo("s[0]")
demo("s[0] = 'A'")          # strings are immutable -> TypeError (caught by demo)
note("int, float, str, tuple, bool, None, frozenset are immutable.",
     "list, dict, set, and most user classes are mutable.")

# frozenset is the immutable twin of set: same membership tests and set
# algebra, but no add()/remove(). Being immutable makes it *hashable*, so it
# can be a dict key or an element of another set, which a plain set cannot.
# Typical uses: a fixed allow-list, or "set of sets". Chapter 03 has more.
admins = frozenset({"admin", "root"})
demo("'root' in admins")
demo("{admins: 'can sudo'}")                 # a set as a dict KEY: only works frozen
demo("{ {'a'}: 1 }")                         # a normal set can't: TypeError (unhashable)

# ===========================================================================
# 4. Everything really means everything
# ===========================================================================
section("4. Everything really means everything")

# Functions are objects. Modules are objects. Types are objects.
def shout(text):
    return text.upper() + "!"

demo("type(shout)")
demo("shout.__name__")      # objects have attributes, accessed with a dot
loud = shout                # tie another name to the same function object
demo("loud('hi')")

# `import` is an ordinary statement, not a header. It runs when Python
# reaches it: find the module, execute it ONCE, cache it in sys.modules, bind
# the name `math` here. So it works mid-file, inside a function, or inside an
# `if`. Convention (PEP 8) is to put imports at the top so readers see the
# dependencies at a glance; later imports are for breaking import cycles,
# deferring a slow import, or optional dependencies. Chapter 08 digs in.
import math
demo("type(math)")

# Why does type(type) exist? type() answers "what made this object?". Classes
# are objects too, so something must have made THEM: that something is `type`,
# the class of classes (a "metaclass"). type is its own type, which ends the
# chain: int is made by type, type is made by type. Chapter 17 shows how.
demo("type(type)")          # yes, even `type` is an object (of type `type`)
demo("type(int)")           # every built-in class was made by type
demo("type(42)")            # 42 was made by int...
demo("type(type(42))")      # ...and int was made by type

# ===========================================================================
# 5. Explore any object
# ===========================================================================
section("5. Explore any object")

# Why is it called dir()? Think "directory listing". Every object carries a
# namespace, a dict-like table of names (its attributes and methods). dir(obj)
# lists the names in that table, exactly like `ls` lists the names in a folder.
# It tells you WHAT is there; help(obj.name) tells you what each one does.
demo("dir('abc')[-5:]")     # last five attribute names of a string object
demo("[n for n in dir([]) if not n.startswith('_')][:6]")
note("dir(obj) lists what obj can do. Names with __double_underscores__",
     "are 'dunder' methods — Python's own hooks. Chapter 09 explains them.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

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

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

shared = [1, 2]
check("same_object: identical", ex_same_object, True, shared, shared)
check("same_object: equal but distinct", ex_same_object, False, [1, 2], [1, 2])

original = [1, 2]
check("safe_append returns new list", ex_safe_append, [1, 2, 3], original, 3)
# This one calls your function again and then looks at `original`, so it can
# only pass once ex_safe_append exists AND leaves its argument alone.
check("safe_append left original alone",
      lambda: (ex_safe_append(original, 3), original)[1], [1, 2])

check("type_name float", ex_type_name, "float", 3.5)
check("type_name list", ex_type_name, "list", [])

summary()
