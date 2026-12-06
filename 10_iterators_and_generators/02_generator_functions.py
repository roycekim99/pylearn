"""
Generator functions and yield

A function with `yield` in it makes a *generator*: an iterator that Python
writes for you. It pauses at each yield and resumes there on the next
next(). You should have done lesson 01. In real code this is the normal way
to produce a sequence: reading logs, paging through results, retries.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. yield pauses the function
# ===========================================================================
section("1. yield pauses the function")

def boot_steps():
    print("    (running: before first yield)")
    yield "power on"
    print("    (running: between yields)")
    yield "load kernel"
    print("    (running: after last yield)")

# Calling it runs NONE of the body. You get a generator object back.
steps = boot_steps()
demo("steps")

# Each next() runs up to the following yield and freezes there, with all
# local variables kept.
demo("next(steps)")
demo("next(steps)")
demo("next(steps)")                 # the rest runs, then StopIteration

# ===========================================================================
# 2. Lesson 01's classes in a few lines
# ===========================================================================
section("2. Lesson 01's classes in a few lines")

def countdown(start):
    while start > 0:
        yield start
        start -= 1

demo("list(countdown(3))")

# Make __iter__ a generator and your class can be looped over many times.
class Rack:
    def __init__(self, *names):
        self.names = names

    def __iter__(self):
        for name in self.names:
            yield name

rack = Rack("app-01", "build-01")
demo("list(rack)")
demo("list(rack)")

# ===========================================================================
# 3. Endless generators
# ===========================================================================
section("3. Endless generators")

# A generator can loop forever, because it only works when asked.
def ticket_numbers(start=1000):
    while True:
        yield start
        start += 1

tickets = ticket_numbers()
demo("next(tickets), next(tickets), next(tickets)")

# Stop from the outside: break, or take a fixed number with zip + range.
demo("[t for _, t in zip(range(4), ticket_numbers())]")
note("list(ticket_numbers()) would never finish and would fill your memory.")

# ===========================================================================
# 4. return ends the generator
# ===========================================================================
section("4. return ends the generator")

def until_blank(lines):
    for line in lines:
        if not line:
            return                  # same as running off the end
        yield line

demo("list(until_blank(['a', 'b', '', 'c']))")

# `return value` is allowed. The value rides on the StopIteration, where a
# for loop never sees it. Lesson 05 shows how `yield from` picks it up.
def counted():
    yield "one"
    return "done"

g = counted()
demo("next(g)")
try:
    next(g)
except StopIteration as stop:
    print(f"  StopIteration carried {stop.value!r}")

# ===========================================================================
# 5. Surprises: one pass, and late errors
# ===========================================================================
section("5. Surprises: one pass, and late errors")

c = countdown(3)
demo("sum(c)")
demo("sum(c)")                      # 0: already used up

# A check at the top of a generator does not run until the first next().
def repeat_host(host, times):
    if times < 0:
        raise ValueError("times must be 0 or more")
    for _ in range(times):
        yield host

bad = repeat_host("app-01", -1)     # no error here
demo("bad")
demo("next(bad)")                   # the error shows up late

# ===========================================================================
# 6. Cleanup with try/finally
# ===========================================================================
section("6. Cleanup with try/finally")

# finally runs when the generator finishes, fails or is closed. This is the
# machinery under @contextmanager (Chapter 12).
def session():
    print("    open session")
    try:
        yield "row 1"
        yield "row 2"
    finally:
        print("    close session")

s = session()
demo("next(s)")
s.close()                           # stop early: the finally block runs
demo("next(s, 'closed generators give nothing more')")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_squares(n: int):
    """
    Generator: yield 0, 1, 4, 9, ... for the first n whole numbers.
    list(ex_squares(4)) -> [0, 1, 4, 9].
    """
    todo()


def ex_powers_of_two():
    """
    ENDLESS generator: 1, 2, 4, 8, 16, ...
    The caller decides when to stop.
    """
    todo()


def ex_non_comments(lines):
    """
    Generator: yield each line that is not blank and does not start with "#",
    with surrounding whitespace stripped. It must stay lazy: pull a line only
    when asked for the next result.
    list(ex_non_comments(["# x", " a ", ""])) -> ["a"].
    """
    todo()


def ex_running_total(numbers):
    """
    Generator: after each number, yield the total so far.
    list(ex_running_total([5, 1, 4])) -> [5, 6, 10].
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _take(gen, n):
    return [next(gen) for _ in range(n)]

def _poisoned():
    yield "first"
    raise RuntimeError("read too far: the generator is not lazy")


check("squares", lambda: list(ex_squares(4)), [0, 1, 4, 9])
check("squares zero", lambda: list(ex_squares(0)), [])
check("powers of two", lambda: _take(ex_powers_of_two(), 5), [1, 2, 4, 8, 16])
check("non_comments", lambda: list(ex_non_comments(["# x", " a ", "", "b"])), ["a", "b"])
check("non_comments lazy", lambda: next(ex_non_comments(_poisoned())), "first")
check("running_total", lambda: list(ex_running_total([5, 1, 4])), [5, 6, 10])
check("running_total empty", lambda: list(ex_running_total([])), [])

summary()
