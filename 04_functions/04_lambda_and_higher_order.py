"""
Lambdas and higher-order functions

Anonymous one-expression functions, passing functions as arguments,
`key=` for sorted/min/max, returning functions, and a peek at the
`operator` module. You should know lessons 01-03 and sorting basics.
"Higher-order" just means "functions that take or return functions" —
it's how you customise sorting, callbacks, and event handlers without
writing a class.
"""

import operator

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. lambda: a function with no name and one expression
# ===========================================================================
section("1. lambda: a function with no name and one expression")

# lambda params: expression   — the expression's value is returned.
# No statements (no if-blocks, no loops, no return keyword) are allowed.
square = lambda x: x * x             # (assigning a lambda is discouraged — use def)
demo("square(7)")
demo("(lambda a, b=2: a ** b)(3)")   # defaults and immediate calls work
demo("(lambda: 42)()")
demo("square.__name__")              # every lambda is called '<lambda>' — bad for tracebacks

def square_def(x):
    return x * x

demo("square_def.__name__")
note("lambda == def with one expression and no name. Use it INLINE as an",
     "argument; the moment you want to name it or add logic, write def.")

# ===========================================================================
# 2. Functions are arguments like any other
# ===========================================================================
section("2. Functions are arguments like any other")

def apply_twice(fn, x):
    return fn(fn(x))

demo("apply_twice(square_def, 3)")
demo("apply_twice(lambda s: s + '!', 'storage-01')")
demo("apply_twice(str.upper, 'storage-01')")       # methods are functions too

hosts = ["storage-01", "gateway-01", "app-01", "build-01"]
demo("list(map(len, hosts))")               # map(fn, iterable): apply to each
demo("list(filter(lambda h: 'a' in h, hosts))")   # keep where fn is truthy
demo("[len(h) for h in hosts]")             # the comprehension form is usually clearer

# ===========================================================================
# 3. key= functions for sorted / min / max
# ===========================================================================
section("3. key= functions for sorted / min / max")

# key= is called ONCE per item and the RESULTS are compared, not the items.
demo("sorted(hosts, key=len)")
demo("sorted(hosts, key=lambda h: h[-1])")  # by last character
demo("max(hosts, key=len)")                 # longest (first on ties)
demo("min(hosts, key=lambda h: (len(h), h))")   # tuple key: length, then alpha

loads = [{"name": "storage-01", "load": 0.4}, {"name": "build-01", "load": 3.1}, {"name": "hv-01", "load": 0.4}]
demo("[d['name'] for d in sorted(loads, key=lambda d: d['load'])]")
# Descending by load, ascending by name on ties: negate the number.
demo("[d['name'] for d in sorted(loads, key=lambda d: (-d['load'], d['name']))]")
demo("sorted(['B', 'a', 'C'], key=str.lower)")
demo("sorted(['B', 'a', 'C'])")             # without key: uppercase first (ASCII)
note("Sorts are stable: items with equal keys keep their input order.")

# ===========================================================================
# 4. Returning functions
# ===========================================================================
section("4. Returning functions")

def make_validator(lo, hi):
    def valid(x):
        return lo <= x <= hi
    return valid                      # the function object, NOT valid()

port_ok = make_validator(1, 65535)
demo("port_ok(8080)")
demo("port_ok(70000)")
demo("list(filter(make_validator(0, 1), [0.4, 3.1, 0.9]))")

def compose(f, g):
    return lambda x: f(g(x))

shout = compose(str.upper, str.strip)
demo("shout('  storage-01 ')")

# ===========================================================================
# 5. The operator module (preview)
# ===========================================================================
section("5. The operator module (preview)")

# operator provides function versions of the operators and item access,
# so you don't need a lambda for the common cases.
demo("operator.add(2, 3)")
demo("sorted(loads, key=operator.itemgetter('load'))[0]['name']")
pairs = [("storage-01", 0.4), ("build-01", 3.1)]
demo("max(pairs, key=operator.itemgetter(1))")
demo("list(map(operator.itemgetter(0), pairs))")
demo("sorted(['b', 'A'], key=operator.methodcaller('lower'))")
note("itemgetter(1) ~ lambda x: x[1]; attrgetter('name') ~ lambda x: x.name.",
     "functools.reduce/partial join the party in chapter 11.")

# ===========================================================================
# 6. Pitfalls
# ===========================================================================
section("6. Pitfalls")

# Lambdas capture variables late, exactly like def (lesson 03):
callbacks = [lambda: n for n in range(3)]
demo("[cb() for cb in callbacks]")
callbacks = [lambda n=n: n for n in range(3)]
demo("[cb() for cb in callbacks]")

# A lambda can't contain statements:
demo("compile('lambda x: return x', '<s>', 'eval')")   # SyntaxError
# But a conditional EXPRESSION is fine:
demo("(lambda t: 'hot' if t > 70 else 'ok')(75)")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_sort_by_last_char(words: list) -> list:
    """New list sorted by each word's LAST character (stable).
    ex_sort_by_last_char(['storage-03', 'hv-02', 'build-01']) -> ['build-01', 'hv-02', 'storage-03'] ('1' < '2' < '3')."""
    todo()


def ex_longest_word(words: list) -> str:
    """The longest word; first one on ties. Use max with key, no loop.
    ex_longest_word(['hv-01', 'storage-01', 'gateway-05']) -> 'storage-01'."""
    todo()


def ex_make_power(n: int):
    """Return a function f(x) = x ** n. ex_make_power(3)(2) -> 8."""
    todo()


def ex_apply_n(fn, n: int, x):
    """Apply fn to x n times: ex_apply_n(lambda v: v * 2, 3, 1) -> 8.
    n == 0 returns x unchanged."""
    todo()


def ex_sort_hosts(hosts: list) -> list:
    """
    hosts is a list of dicts with 'name' and 'load'. Return the NAMES
    ordered by load descending, then name ascending.
    ex_sort_hosts([{'name': 'storage-01', 'load': 0.4}, {'name': 'build-01', 'load': 3.1},
                   {'name': 'hv-01', 'load': 0.4}]) -> ['build-01', 'hv-01', 'storage-01'].
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("sort_by_last_char", ex_sort_by_last_char, ["build-01", "hv-02", "storage-03"], ["storage-03", "hv-02", "build-01"])
check("sort_by_last_char empty", ex_sort_by_last_char, [], [])
check("longest_word", ex_longest_word, "storage-01", ["hv-01", "storage-01", "gateway-05"])
check("longest_word tie", ex_longest_word, "abc", ["abc", "xyz"])
check("make_power cube", lambda: ex_make_power(3)(2), 8)
check("make_power zero", lambda: ex_make_power(0)(99), 1)
check("apply_n", ex_apply_n, 8, lambda v: v * 2, 3, 1)
check("apply_n zero times", ex_apply_n, "x", str.upper, 0, "x")
check("sort_hosts", ex_sort_hosts, ["build-01", "hv-01", "storage-01"],
      [{"name": "storage-01", "load": 0.4}, {"name": "build-01", "load": 3.1}, {"name": "hv-01", "load": 0.4}])
check("sort_hosts empty", ex_sort_hosts, [], [])

summary()
