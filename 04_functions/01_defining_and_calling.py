"""
Defining and calling functions

`def`, parameters vs arguments, `return` vs `print`, the implicit `None`,
docstrings, positional vs keyword arguments and default values. You should
know variables, strings and `if`. Every reusable piece of behaviour in
Python is a function; getting the calling conventions right is what lets
you read library documentation.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. def creates a function object
# ===========================================================================
section("1. def creates a function object")

# `def` binds a name to a function object. Nothing inside runs until you
# CALL it with parentheses. `host` is a PARAMETER; 'nas' is an ARGUMENT.
def ping(host):
    return f"PING {host} ... ok"

demo("ping")                         # the function object itself
demo("ping('nas')")                  # calling it
demo("type(ping)")
demo("ping.__name__")

# ===========================================================================
# 2. return vs print
# ===========================================================================
section("2. return vs print")

# print() shows something on screen. return hands a value BACK to the
# caller. A function that only prints returns None — so you can't use
# its result.
def shout_print(text):
    print(f"  {text.upper()}!")

def shout_return(text):
    return f"{text.upper()}!"

result = shout_print("hello")        # prints as a side effect ...
demo("result")                       # ... but the function returned None
demo("shout_return('hello')")
demo("shout_return('hello') + ' Again!'")   # a returned value can be combined
demo("shout_print('x') + ' Again!'")        # None + str -> TypeError

# `return` ends the function immediately. Code after it never runs.
# A function with no return (or a bare `return`) returns None.
def classify(load):
    if load > 2:
        return "busy"
    if load > 0.5:
        return "normal"
    # fell through: implicit `return None`

demo("classify(3)")
demo("classify(0.1)")
note("Rule: compute in functions, print at the edges (main program / CLI).")

# ===========================================================================
# 3. Returning several values
# ===========================================================================
section("3. Returning several values")

# `return a, b` returns ONE tuple; the caller usually unpacks it.
def min_max(nums):
    return min(nums), max(nums)

demo("min_max([3, 9, 1])")
lo, hi = min_max([3, 9, 1])
demo("hi - lo")

# ===========================================================================
# 4. Docstrings
# ===========================================================================
section("4. Docstrings")

# A string as the FIRST statement in the body is the docstring. help() and
# editors show it; it lives in __doc__. Say what it returns, not how.
def uptime_percent(up_seconds, total_seconds):
    """Return availability as a percentage, 0.0-100.0.

    uptime_percent(90, 100) -> 90.0
    """
    return 100 * up_seconds / total_seconds

demo("uptime_percent.__doc__.splitlines()[0]")
demo("uptime_percent(90, 100)")
note("Every exercise in this course is specified by its docstring — same idea.")

# ===========================================================================
# 5. Positional and keyword arguments
# ===========================================================================
section("5. Positional and keyword arguments")

def connect(host, port, user):
    return f"{user}@{host}:{port}"

demo("connect('nas', 22, 'royce')")                 # positional: by order
demo("connect(host='nas', user='royce', port=22)")  # keyword: by name, any order
demo("connect('nas', user='royce', port=22)")       # mix: positional first
demo("connect('nas', 22)")                          # missing -> TypeError
demo("connect('nas', 22, 'royce', 'x')")            # too many -> TypeError
demo("connect('nas', 22, usr='royce')")             # typo -> TypeError
# connect(host='nas', 22, 'royce') is a SyntaxError: positional after keyword.
note("Keywords make calls self-documenting: open(path, 'r', encoding='utf-8').")

# ===========================================================================
# 6. Default values
# ===========================================================================
section("6. Default values")

# Parameters with defaults are optional at the call site. Defaults must
# come AFTER parameters without defaults.
def connect2(host, port=22, user="royce"):
    return f"{user}@{host}:{port}"

demo("connect2('nas')")
demo("connect2('nas', 2222)")
demo("connect2('nas', user='admin')")   # skip port, set user by keyword

# Defaults are evaluated ONCE, when `def` runs — not on each call. That's
# harmless for numbers/strings and a famous trap for lists (lesson 03).
def stamp(label, when=print("  <- default evaluated now, at def time>")):
    return label

demo("stamp('a')")                   # nothing printed: default already computed
demo("connect2.__defaults__")        # the stored default objects

# Use None as "not given" when the real default should be computed per call:
def tags_for(host, extra=None):
    tags = ["lan"]
    if extra is not None:
        tags.extend(extra)
    return tags

demo("tags_for('nas')")
demo("tags_for('nas', ['nfs'])")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_c_to_f(celsius: float) -> float:
    """Convert Celsius to Fahrenheit: F = C * 9/5 + 32. ex_c_to_f(100) -> 212.0.
    RETURN the value, don't print it."""
    todo()


def ex_describe(name: str, role: str = "worker") -> str:
    """
    Return '<name> (<role>)'. role defaults to 'worker'.
    ex_describe('nas') -> 'nas (worker)'; ex_describe('pve', role='hypervisor')
    -> 'pve (hypervisor)'.
    """
    todo()


def ex_stats(nums: list) -> tuple:
    """Return (smallest, largest, mean) of a non-empty list of numbers.
    ex_stats([2, 4, 9]) -> (2, 9, 5.0)."""
    todo()


def ex_make_url(host: str, port: int = 80, scheme: str = "http") -> str:
    """
    Return '<scheme>://<host>:<port>', but omit ':<port>' when the port is
    the scheme's default (80 for http, 443 for https).
    ex_make_url('nas') -> 'http://nas'; ex_make_url('nas', 8080) ->
    'http://nas:8080'; ex_make_url('nas', 443, 'https') -> 'https://nas'.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("c_to_f 100", ex_c_to_f, 212.0, 100)
check("c_to_f -40", ex_c_to_f, -40.0, -40)
check("describe default", ex_describe, "nas (worker)", "nas")
check("describe keyword", ex_describe, "pve (hypervisor)", "pve", role="hypervisor")
check("stats", ex_stats, (2, 9, 5.0), [2, 4, 9])
check("stats single", ex_stats, (7, 7, 7.0), [7])
check("make_url default", ex_make_url, "http://nas", "nas")
check("make_url port", ex_make_url, "http://nas:8080", "nas", 8080)
check("make_url https default", ex_make_url, "https://nas", "nas", 443, "https")
check("make_url https 8443", ex_make_url, "https://nas:8443", "nas", scheme="https", port=8443)

summary()
