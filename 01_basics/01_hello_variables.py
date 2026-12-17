"""
Hello, variables: names, values, and types

The first lesson proper. You already know (from chapter 00) that a variable
is a name tied to an object. Here you practise creating names, see the core
built-in types, and learn the naming rules that every Python codebase uses.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. print and comments
# ===========================================================================
section("1. print and comments")

# Anything after a # on a line is a comment. Python ignores it. You should not.
print("Hello from pylearn")          # this is a call to the built-in print()
print("one", "two", "three")         # several values -> separated by spaces
print()                              # empty call -> blank line

# ===========================================================================
# 2. Assignment
# ===========================================================================
section("2. Assignment")

# name = expression. Python evaluates the right side first, then binds the name.
hostname = "app-01"
cpu_cores = 6
ram_gb = 8.0
is_online = True
gpu = None                           # None means "no value"; it is its own type

demo("hostname")
demo("cpu_cores")
demo("ram_gb")
demo("is_online")
demo("gpu")

# You can rebind a name to a new object at any time, of any type:
cpu_cores = cpu_cores + 2            # read old value, compute, rebind
demo("cpu_cores")
cpu_cores += 2                       # augmented assignment: shorthand for the above
demo("cpu_cores")

# ===========================================================================
# 3. The core types
# ===========================================================================
section("3. The core types")

# type() tells you what kind of object a name points at.
demo("type(hostname)")               # str   - text
demo("type(cpu_cores)")              # int   - whole numbers, unlimited size
demo("type(ram_gb)")                 # float - decimal numbers (approximate!)
demo("type(is_online)")              # bool  - True / False
demo("type(gpu)")                    # NoneType

# The type matters: the same operator means different things per type.
demo("3 + 4")
demo("'3' + '4'")                    # + on strings is concatenation
demo("'3' + 4")                      # mixing -> TypeError. Python refuses to guess.
demo("'3' * 4")                      # * on a string repeats it
note("Python is *strongly* typed: it won't silently convert str to int.",
     "Convert explicitly: int('3') + 4")
demo("int('3') + 4")
demo("str(3) + '4'")
demo("float('2.5')")
demo("int('abc')")                   # conversion can fail -> ValueError

# ===========================================================================
# 4. Multiple assignment and swapping
# ===========================================================================
section("4. Multiple assignment and swapping")

# Bind several names at once (this is tuple unpacking; chapter 03 goes deep):
x, y = 10, 20
demo("x, y")
x, y = y, x                          # swap without a temp variable
demo("x, y")

a = b = c = 0                        # chained: all three names -> the same 0
demo("a, b, c")

# ===========================================================================
# 5. Naming rules and conventions
# ===========================================================================
section("5. Naming rules and conventions")

# Rules (Python enforces): letters, digits, underscores; can't start with a
# digit; case-sensitive; can't be a keyword (if, for, class, ...).
# Conventions (humans enforce, see PEP 8):
#   snake_case      for variables and functions      -> disk_free_gb
#   UPPER_SNAKE     for constants (just a convention) -> MAX_RETRIES = 3
#   CapWords        for classes                       -> class HomeServer:
#   _leading        "internal, please don't touch"    -> _cache
MAX_RETRIES = 3
_internal_counter = 0
demo("MAX_RETRIES")

import keyword
demo("keyword.iskeyword('class')")
demo("len(keyword.kwlist)")
note("Shadowing built-ins is legal but painful: never name a variable",
     "list, str, id, input, max, sum, type ... you lose the built-in.")

# ===========================================================================
# 6. Deleting names
# ===========================================================================
section("6. Deleting names")

temp = 123
del temp                             # remove the NAME (the object is freed if unreferenced)
demo("temp")                         # NameError: the name no longer exists

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_describe(value) -> str:
    """
    Return a string 'VALUE is a TYPENAME', using the type's name.
    ex_describe(3) -> '3 is a int'      ex_describe('hi') -> 'hi is a str'
    Hint: type(value).__name__ gives the name; convert value with str().
    """
    todo()


def ex_celsius_to_fahrenheit(c: float) -> float:
    """Convert Celsius to Fahrenheit: F = C * 9/5 + 32. ex(100) -> 212.0"""
    todo()


def ex_swap_pair(pair: tuple) -> tuple:
    """Given a 2-tuple (a, b) return (b, a). ex_swap_pair((1, 2)) -> (2, 1)"""
    todo()


def ex_parse_and_add(a: str, b: str) -> int:
    """Both arguments are strings containing integers. Return their numeric sum.
    ex_parse_and_add('40', '2') -> 42   (not '402'!)"""
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("describe int", ex_describe, "3 is a int", 3)
check("describe str", ex_describe, "hi is a str", "hi")
check("describe None", ex_describe, "None is a NoneType", None)
check("c_to_f boiling", ex_celsius_to_fahrenheit, 212.0, 100)
check("c_to_f freezing", ex_celsius_to_fahrenheit, 32.0, 0)
check("swap_pair", ex_swap_pair, (2, 1), (1, 2))
check("parse_and_add", ex_parse_and_add, 42, "40", "2")
check("parse_and_add negative", ex_parse_and_add, -5, "-10", "5")

summary()
