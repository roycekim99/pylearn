"""
yield from, send and close

A generator can hand over to another generator, and the caller can push
values back into a paused one. You should have done lessons 01-02. In real
code `yield from` is common for walking trees; `send` is rare, but it
explains how coroutines grew out of generators (Chapter 16 uses them).
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. yield from: pass items straight through
# ===========================================================================
section("1. yield from: pass items straight through")

def long_way(groups):
    for group in groups:
        for item in group:
            yield item

def short_way(groups):
    for group in groups:
        yield from group            # any iterable works

demo("list(long_way([[1, 2], [3]]))")
demo("list(short_way([[1, 2], 'ab']))")

# ===========================================================================
# 2. Recursion over a tree
# ===========================================================================
section("2. Recursion over a tree")

TREE = {"etc": {"hosts": 1, "ssh": {"config": 2}}, "motd": 3}

# Each level yields its own files and delegates folders to a new generator.
def paths(tree, prefix=""):
    for name, child in tree.items():
        full = f"{prefix}/{name}"
        if isinstance(child, dict):
            yield from paths(child, full)
        else:
            yield full

demo("list(paths(TREE))")
note("Without `from` you would yield generator objects instead of paths.")

# ===========================================================================
# 3. The return value of a sub-generator
# ===========================================================================
section("3. The return value of a sub-generator")

# `x = yield from sub()` passes sub's items out to your caller, and x gets
# whatever sub returned.
def copy_files(names):
    for name in names:
        yield f"copied {name}"
    return len(names)

def backup():
    total = yield from copy_files(["a.db", "b.db"])
    total += yield from copy_files(["notes.txt"])
    yield f"finished: {total} files"

demo("list(backup())")

# ===========================================================================
# 4. send(): talking back to a paused generator
# ===========================================================================
section("4. send(): talking back to a paused generator")

# `value = yield result` does two things: it hands result out, and when the
# generator resumes, value is whatever the caller sent in.
def running_average():
    total, count, average = 0.0, 0, None
    while True:
        reading = yield average
        total += reading
        count += 1
        average = total / count

avg = running_average()
# First you must run up to the first yield. This is called *priming*.
demo("next(avg)")
demo("avg.send(10)")
demo("avg.send(20)")
demo("avg.send(60)")

fresh = running_average()
demo("fresh.send(5)")               # TypeError: not primed yet
# next(gen) is the same as gen.send(None).

# ===========================================================================
# 5. close() and throw()
# ===========================================================================
section("5. close() and throw()")

# close() raises GeneratorExit inside the generator at the paused yield.
# throw() raises any exception you like there.
def worker():
    handled = 0
    try:
        while True:
            try:
                job = yield handled
            except ValueError as exc:
                print(f"    worker caught: {exc}")
                continue
            handled += 1
            print(f"    working on {job}")
    finally:
        print(f"    worker stopping after {handled} job(s)")

w = worker()
next(w)
demo("w.send('rotate logs')")
demo("w.throw(ValueError('bad job'))")
w.close()
demo("next(w, 'closed')")

# ===========================================================================
# 6. Where this went
# ===========================================================================
section("6. Where this went")

note("Python used to build async code from generators and `yield from`.",
     "Today you write `async def` and `await` instead. The idea is the same:",
     "a function that pauses and is resumed later. See Chapter 16.",
     "For everyday data work you need `yield` and `yield from`. If you find",
     "yourself using send() a lot, a small class is usually easier to read.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_interleave_headers(sections: dict):
    """
    Generator: for each key in order, yield "# key" and then every line of
    its list. Use yield from for the lines.
    list(ex_interleave_headers({"a": ["1"]})) -> ["# a", "1"].
    """
    todo()


def ex_flatten(nested):
    """
    Generator: yield the non-list values of an arbitrarily nested list, in
    order, using recursion and yield from. Strings count as single values.
    list(ex_flatten([1, [2, ["ab", []]], 3])) -> [1, 2, "ab", 3].
    """
    todo()


def ex_highest_seen():
    """
    Generator used with send(). After priming with next() (which gives None),
    each send(number) returns the highest number sent so far.
    """
    todo()


def ex_count_and_report(items):
    """
    Generator: yield every item, then return how many there were.
    Hint: the number travels on StopIteration, so `yield from` can read it.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _highest(values):
    gen = ex_highest_seen()
    first = next(gen)
    return [first] + [gen.send(v) for v in values]

def _report(items):
    def outer():
        n = yield from ex_count_and_report(items)
        yield f"n={n}"
    return list(outer())


check("headers", lambda: list(ex_interleave_headers({"a": ["1", "2"], "b": []})),
      ["# a", "1", "2", "# b"])
check("flatten", lambda: list(ex_flatten([1, [2, ["ab", []]], 3])), [1, 2, "ab", 3])
check("flatten empty", lambda: list(ex_flatten([])), [])
check("highest_seen", _highest, [None, 4, 4, 9], [4, 2, 9])
check("count_and_report", _report, ["x", "y", "n=2"], ["x", "y"])

summary()
