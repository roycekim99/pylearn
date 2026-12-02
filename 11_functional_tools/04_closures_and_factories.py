"""
Closures and function factories

A closure is an inner function that remembers variables from the function
that created it, even after that outer function has returned. You met
scope and `nonlocal` in Chapter 04; here you use them on purpose to build
configurable functions. In real code closures are everywhere: callbacks,
decorators (next chapter), and small stateful helpers where a class would
be overkill.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. A function factory
# ===========================================================================
section("1. A function factory")

# make_multiplier returns a brand-new function each time it is called.
# The inner function refers to `factor`, which is NOT its own variable:
# it is a *free variable* captured from the enclosing scope.
def make_multiplier(factor):
    def multiply(x):
        return x * factor
    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)
demo("double(10)")
demo("triple(10)")
demo("double is triple")        # two distinct function objects ...
demo("double.__name__")         # ... both named 'multiply'
note("make_multiplier has RETURNED, yet `double` still knows factor == 2.",
     "That remembering is what makes it a closure.")

# ===========================================================================
# 2. Counters and nonlocal
# ===========================================================================
section("2. Counters and nonlocal")

# Reading an outer variable just works. REBINDING one needs `nonlocal`,
# otherwise Python treats the assignment as creating a new local.
def make_counter_broken():
    count = 0
    def tick():
        count += 1            # UnboundLocalError: count is local here but unset
        return count
    return tick

def make_counter():
    count = 0
    def tick():
        nonlocal count        # "count means the one in make_counter"
        count += 1
        return count
    return tick

broken = make_counter_broken()
demo("broken()")

clicks = make_counter()
clicks(); clicks()
demo("clicks()")
other = make_counter()        # each factory call gets its OWN count
demo("other()")

# Mutating (not rebinding) a captured list works without nonlocal, because
# `log.append` doesn't assign to the name `log`.
def make_logger():
    log = []
    def record(msg):
        log.append(msg)
        return len(log)
    return record

record = make_logger()
record("boot"); record("mount /vault")
demo("record('start docker')")

# ===========================================================================
# 3. Configuring behaviour with closures
# ===========================================================================
section("3. Configuring behaviour with closures")

# Factories let you bake settings in once and hand out a simple callable.
def make_validator(lo, hi, unit=""):
    def is_ok(value):
        return lo <= value <= hi
    is_ok.__doc__ = f"True if {lo}{unit} <= value <= {hi}{unit}"
    return is_ok

cpu_ok = make_validator(0, 85, "C")
demo("cpu_ok(71.5)")
demo("cpu_ok(91)")
demo("cpu_ok.__doc__")
demo("list(filter(make_validator(20, 25), [18.2, 21.5, 23.8, 26.0]))")

# A tagger that formats log lines with a fixed prefix:
def make_tagger(prefix):
    return lambda msg: f"[{prefix}] {msg}"

warn = make_tagger("WARN")
demo("warn('disk at 91%')")

# ===========================================================================
# 4. Closures vs classes
# ===========================================================================
section("4. Closures vs classes")

# The same counter as a class. Both are valid; pick by taste and size:
#   closure  -> one behaviour, little state, you want a plain callable
#   class    -> several methods, state you want to inspect/reset, or
#               you need __repr__, equality, inheritance...
class Counter:
    def __init__(self):
        self.count = 0
    def __call__(self):
        self.count += 1
        return self.count
    def reset(self):
        self.count = 0

c = Counter()
c(); c()
demo("c()")
demo("c.count")                 # state is visible from outside
c.reset()
demo("c()")
note("A closure's state is hidden -- a feature until you need to debug it.")

# ===========================================================================
# 5. Looking inside a closure
# ===========================================================================
section("5. Looking inside a closure")

# The captured variables live in `cells`, reachable via __closure__.
demo("double.__closure__")
demo("double.__code__.co_freevars")               # names of free variables
demo("[cell.cell_contents for cell in double.__closure__]")
demo("triple.__closure__[0].cell_contents")
demo("make_multiplier.__closure__")               # not a closure: None
demo("clicks.__closure__[0].cell_contents")      # the counter's current value

note("co_freevars and __closure__ line up index by index.",
     "Debuggers and inspect.getclosurevars() use exactly this.")

# ===========================================================================
# 6. The late-binding bug (recap) and the fix
# ===========================================================================
section("6. The late-binding bug (recap) and the fix")

# Closures capture VARIABLES, not values. All three lambdas share the one
# loop variable `i`, which is 2 by the time anyone calls them.
adders = [lambda x: x + i for i in range(3)]
demo("[add(10) for add in adders]")             # [12, 12, 12] -- surprise

# Fix 1: a default argument is evaluated at definition time.
adders = [lambda x, i=i: x + i for i in range(3)]
demo("[add(10) for add in adders]")

# Fix 2: a factory. Each call creates a fresh scope with its own `n`.
def make_adder(n):
    return lambda x: x + n

adders = [make_adder(i) for i in range(3)]
demo("[add(10) for add in adders]")
demo("[a.__closure__[0].cell_contents for a in adders]")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_make_counter(start: int = 0):
    """
    Return a function that returns start + 1 on its first call, start + 2 on
    the second, and so on. Each call to ex_make_counter is independent.
    c = ex_make_counter(10); c() -> 11; c() -> 12.  Hint: nonlocal.
    """
    todo()


def ex_make_accumulator():
    """
    Return a function add(x) that adds x to a running total and returns the
    new total. acc = ex_make_accumulator(); acc(5) -> 5; acc(2.5) -> 7.5.
    """
    todo()


def ex_make_adders(n: int) -> list:
    """
    Return a list of n functions where the k-th function adds k to its
    argument (avoid the late-binding bug!).
    fs = ex_make_adders(3); [f(10) for f in fs] -> [10, 11, 12].  n == 0 -> [].
    """
    todo()


def ex_captured(fn) -> dict:
    """
    Return a dict mapping each free-variable name of closure `fn` to its
    current captured value. For a function with no closure return {}.
    ex_captured(make_multiplier(7)) -> {"factor": 7}.
    Hint: __code__.co_freevars and __closure__ are parallel sequences.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _counter_ok():
    c = ex_make_counter(10)
    d = ex_make_counter()
    return (c(), c(), d(), c()) == (11, 12, 1, 13)


def _acc_ok():
    acc = ex_make_accumulator()
    return (acc(5), acc(2.5), acc(-7.5)) == (5, 7.5, 0.0)


def _adders_ok():
    return [f(10) for f in ex_make_adders(3)] == [10, 11, 12]


check("make_counter independent counts", _counter_ok, True)
check("make_accumulator running total", _acc_ok, True)
check("make_adders no late binding", _adders_ok, True)
check("make_adders zero", ex_make_adders, [], 0)
check("captured multiplier", ex_captured, {"factor": 7}, make_multiplier(7))
check("captured validator", ex_captured, {"hi": 85, "lo": 0}, make_validator(0, 85))
check("captured plain function", ex_captured, {}, make_multiplier)

summary()
