"""
Functions are values: dispatch tables and callables

A function is an object like any other. You can give it another name, put
it in a list or dict, pass it to a function, return it from one, and even
hang attributes on it. You should already know how to define functions and
use *args/**kwargs (Chapter 04). In real code this is how you replace long
if/elif chains, build plugin systems, and write code that adapts at runtime.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. A function is just an object with a name
# ===========================================================================
section("1. A function is just an object with a name")

def celsius_to_f(c: float) -> float:
    return c * 9 / 5 + 32

# No parentheses = the function object itself. Parentheses = call it.
demo("celsius_to_f")
demo("celsius_to_f(100)")
demo("type(celsius_to_f)")

# A second name for the same object. Nothing is copied.
convert = celsius_to_f
demo("convert(0)")
demo("convert is celsius_to_f")
demo("convert.__name__")          # the object remembers its ORIGINAL name

# ===========================================================================
# 2. Passing functions in
# ===========================================================================
section("2. Passing functions in")

readings = [21.5, 19.0, 23.8, 18.2]

# sorted() takes a function through `key`. You already used this; now notice
# that `key=len` passes the len FUNCTION OBJECT, not a call to it.
demo("sorted(['app-01', 'storage-01', 'gateway-01'], key=len)")

# Your own function can accept a function too. This is a *higher-order
# function*: a function that takes or returns functions.
def transform_all(fn, values):
    return [fn(v) for v in values]

demo("transform_all(celsius_to_f, readings)")
demo("transform_all(round, readings)")
demo("transform_all(lambda x: x > 20, readings)")

# ===========================================================================
# 3. Dispatch tables: a dict of functions replaces if/elif
# ===========================================================================
section("3. Dispatch tables: a dict of functions replaces if/elif")

# The if/elif way. Every new command means editing this function.
def run_command_v1(cmd, host):
    if cmd == "ping":
        return f"PING {host}"
    elif cmd == "reboot":
        return f"REBOOT {host}"
    elif cmd == "status":
        return f"{host}: up"
    else:
        return f"unknown command {cmd!r}"

# The dispatch-table way. The dict maps a name to a function. Adding a
# command is adding one dict entry; nothing else changes.
def ping(host):   return f"PING {host}"
def reboot(host): return f"REBOOT {host}"
def status(host): return f"{host}: up"

COMMANDS = {"ping": ping, "reboot": reboot, "status": status}

def run_command(cmd, host):
    # dict.get with a default function handles the unknown case.
    handler = COMMANDS.get(cmd, lambda h: f"unknown command {cmd!r}")
    return handler(host)

demo("run_command('ping', 'storage-01')")
demo("run_command('status', 'gateway-01')")
demo("run_command('dance', 'storage-01')")
demo("sorted(COMMANDS)")            # bonus: you get the list of commands for free
note("Look up `match` (Chapter 02) for the third option; dispatch tables",
     "win when the set of handlers grows or is built at runtime.")

# ===========================================================================
# 4. Returning functions
# ===========================================================================
section("4. Returning functions")

# A function that builds and returns another function. The returned function
# "remembers" `suffix` — this is a *closure*, explored fully in lesson 04.
def make_suffixer(suffix):
    def add_suffix(name):
        return name + suffix
    return add_suffix

lan = make_suffixer(".lan")
demo("lan('app-01')")
demo("make_suffixer('.local')('storage-01')")   # build and call in one go
demo("lan.__name__")                     # it's the inner def's name

# ===========================================================================
# 5. Function attributes
# ===========================================================================
section("5. Function attributes")

# Functions have a __dict__ like most objects, so you can attach metadata.
# Used for: marking handlers, counting calls, registering plugins.
def handle_alert(msg):
    handle_alert.count += 1
    return f"ALERT: {msg}"

handle_alert.count = 0          # attach an attribute AFTER definition
handle_alert.severity = "high"
handle_alert("disk full")
handle_alert("temp 85C")
demo("handle_alert.count")
demo("handle_alert.severity")
demo("sorted(vars(handle_alert))")

# Built-in attributes you will meet again: __name__, __doc__, __defaults__
def greet(name, punct="!"):
    """Say hi."""
    return f"hi {name}{punct}"

demo("greet.__doc__")
demo("greet.__defaults__")
demo("greet.__code__.co_varnames")

# ===========================================================================
# 6. callable(): can I put parentheses after it?
# ===========================================================================
section("6. callable(): can I put parentheses after it?")

demo("callable(greet)")
demo("callable(len)")
demo("callable(int)")           # classes are callable: int('3') constructs
demo("callable('text')")
demo("callable(None)")

# Any object with a __call__ method is callable. Lesson 04 compares this
# style to closures.
class Repeater:
    def __init__(self, times):
        self.times = times
    def __call__(self, text):
        return text * self.times

twice = Repeater(2)
demo("callable(twice)")
demo("twice('ab')")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_apply_n(fn, n: int, x):
    """
    Apply fn to x, n times, and return the final value.
    ex_apply_n(lambda v: v * 2, 3, 1) -> 8.  With n == 0 return x unchanged.
    """
    todo()


def ex_calc(op: str, a: float, b: float):
    """
    Evaluate `a op b` for op in "+", "-", "*", "/" using a dict dispatch
    table (no if/elif chain!). Return None for an unknown op.
    ex_calc("*", 6, 7) -> 42.  ex_calc("^", 1, 2) -> None.
    """
    todo()


def ex_compose(*fns):
    """
    Return a NEW function that applies the given functions right-to-left,
    like maths: ex_compose(f, g)(x) == f(g(x)).
    ex_compose(str, abs)(-5) -> "5".  With no functions, return the
    identity: ex_compose()(7) -> 7.
    """
    todo()


def ex_count_callables(items: list) -> int:
    """
    Return how many items are callable. Remember that classes count.
    ex_count_callables([len, 1, "a", print, int]) -> 3.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("apply_n doubles thrice", ex_apply_n, 8, lambda v: v * 2, 3, 1)
check("apply_n zero times", ex_apply_n, "same", lambda v: v + "!", 0, "same")
check("calc multiply", ex_calc, 42, "*", 6, 7)
check("calc divide", ex_calc, 2.5, "/", 5, 2)
check("calc unknown op", ex_calc, None, "^", 1, 2)
check("compose str(abs(x))", lambda: ex_compose(str, abs)(-5), "5")
check("compose empty is identity", lambda: ex_compose()(7), 7)
check("count_callables mixed", ex_count_callables, 3, [len, 1, "a", print, int])
check("count_callables none", ex_count_callables, 0, [1, "a", None])

summary()
