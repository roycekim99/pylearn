"""
Scope and closures (and two famous traps)

Where Python looks for a name (LEGB), what `global` and `nonlocal` do,
how inner functions remember outer variables (closures), the late-binding
bug when you build closures in a loop, and the mutable default argument
trap. You should know lesson 01 and lists. These two traps appear in
every "Python gotchas" list because they bite real projects.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. LEGB: Local, Enclosing, Global, Builtins
# ===========================================================================
section("1. LEGB: Local, Enclosing, Global, Builtins")

# When you USE a name, Python searches these scopes in order and takes the
# first hit. Assigning inside a function always creates a LOCAL name.
site = "lab"                         # Global (module level)

def outer():
    site = "rack-1"                  # Enclosing (from inner's point of view)
    def inner():
        site = "shelf"               # Local
        return site
    return inner(), site

demo("outer()")
demo("site")                         # the global was never touched
demo("len")                          # Builtins: the last place searched

# Shadowing a builtin is legal and a classic mistake:
len = 42
demo("len('abc')")                   # TypeError: 'int' object is not callable
del len                              # remove our global; the builtin is visible again
demo("len('abc')")

# ===========================================================================
# 2. Assignment makes a name local — UnboundLocalError
# ===========================================================================
section("2. Assignment makes a name local — UnboundLocalError")

counter = 0

def bump_broken():
    counter += 1                     # compiler sees an assignment -> counter is LOCAL
    return counter                   # ... but it's read before being set

demo("bump_broken()")

def bump_global():
    global counter                   # "counter means the module-level one"
    counter += 1
    return counter

demo("bump_global()")
demo("counter")
note("`global` works but hides data flow. Prefer: return the new value,",
     "or keep state in an object (chapter 09).")

# ===========================================================================
# 3. nonlocal: write to an enclosing scope
# ===========================================================================
section("3. nonlocal: write to an enclosing scope")

def make_counter():
    count = 0
    def tick():
        nonlocal count               # without this: UnboundLocalError, as above
        count += 1
        return count
    return tick

tick = make_counter()
demo("tick(), tick(), tick()")
other = make_counter()               # each call to make_counter gets a fresh `count`
demo("other()")
demo("tick()")                       # the first counter kept its own state

# ===========================================================================
# 4. Closures remember their enclosing variables
# ===========================================================================
section("4. Closures remember their enclosing variables")

# `tick` above is a CLOSURE: a function plus the variables it captured.
# The captured variables live in `cells`; the function sees them by
# REFERENCE, so it observes later changes to them.
def make_multiplier(factor):
    def multiply(x):
        return x * factor
    return multiply

triple = make_multiplier(3)
demo("triple(10)")
demo("triple.__closure__[0].cell_contents")    # the captured `factor`

def make_greeter():
    greeting = "hi"
    def greet(name):
        return f"{greeting} {name}"
    greeting = "hello"               # changed AFTER greet was defined
    return greet

demo("make_greeter()('storage-01')")        # sees 'hello': looked up at CALL time
note("A closure captures the VARIABLE, not the value it had at def time.")

# ===========================================================================
# 5. The late-binding closure bug
# ===========================================================================
section("5. The late-binding closure bug")

# Build three functions in a loop, each meant to return its own i:
funcs = []
for i in range(3):
    funcs.append(lambda: i)
demo("[f() for f in funcs]")         # [2, 2, 2] — all share the one `i`
demo("i")                            # the loop variable, now 2

# Fix 1: bind the CURRENT value as a default argument (evaluated at def time).
funcs = [lambda i=i: i for i in range(3)]
demo("[f() for f in funcs]")

# Fix 2: a factory function gives each closure its own scope.
def make_returner(value):
    return lambda: value
funcs = [make_returner(i) for i in range(3)]
demo("[f() for f in funcs]")
note("Fix 3 is functools.partial — lesson 04 and chapter 11.")

# ===========================================================================
# 6. The mutable default argument trap
# ===========================================================================
section("6. The mutable default argument trap")

# Defaults are created ONCE at def time (lesson 01). A list default is
# therefore ONE list shared by every call that doesn't pass its own.
def add_tag_broken(tag, tags=[]):
    tags.append(tag)
    return tags

demo("add_tag_broken('lan')")
demo("add_tag_broken('wifi')")       # ['lan', 'wifi'] — the first call leaked in
demo("add_tag_broken.__defaults__")  # the shared list, visibly growing

def add_tag(tag, tags=None):
    if tags is None:                 # the idiom: None sentinel, fresh list inside
        tags = []
    tags.append(tag)
    return tags

demo("add_tag('lan')")
demo("add_tag('wifi')")
note("Same rule for dict and set defaults. Tuples/str/int defaults are safe",
     "because they can't be mutated.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_make_counter(start: int = 0):
    """
    Return a function that returns start+1, start+2, ... on successive
    calls. c = ex_make_counter(); c() -> 1; c() -> 2. Use nonlocal.
    """
    todo()


def ex_make_adders(ns: list) -> list:
    """
    Return a list of functions, one per n in ns, where the k-th function
    adds ns[k] to its argument. fs = ex_make_adders([1, 10]);
    fs[0](5) -> 6; fs[1](5) -> 15. Beware late binding!
    """
    todo()


def ex_append_safe(item, bucket: list | None = None) -> list:
    """
    Append item to bucket and return it; when bucket is not given, start
    a NEW list each call. ex_append_safe(1) -> [1]; ex_append_safe(2) -> [2]
    (not [1, 2]!). ex_append_safe(3, [1]) -> [1, 3].
    """
    todo()


def ex_make_accumulator(start: float):
    """
    Return a function acc(x) that adds x to a running total (starting at
    start) and returns the new total. acc = ex_make_accumulator(100);
    acc(10) -> 110; acc(-5) -> 105.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _counter_sequence():
    c = ex_make_counter()
    return [c(), c(), c()]


def _adders_result():
    fs = ex_make_adders([1, 10, 100])
    return [f(5) for f in fs]


def _two_fresh_calls():
    return ex_append_safe(1), ex_append_safe(2)


def _acc_sequence():
    acc = ex_make_accumulator(100)
    return [acc(10), acc(-5)]


check("make_counter 1 2 3", _counter_sequence, [1, 2, 3])
check("make_counter from 10", lambda: ex_make_counter(10)(), 11)
check("make_adders (late binding!)", _adders_result, [6, 15, 105])
check("make_adders empty", ex_make_adders, [], [])
check("append_safe fresh each call", _two_fresh_calls, ([1], [2]))
check("append_safe given bucket", ex_append_safe, [1, 3], 3, [1])
check("make_accumulator", _acc_sequence, [110, 105])

summary()
