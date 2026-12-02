"""
Profiling: cProfile, pstats, tracemalloc and getsizeof

A benchmark tells you THAT code is slow; a profiler tells you WHERE. This
lesson profiles a deliberately slow function with cProfile, reads the
pstats table, measures memory with tracemalloc, and shows why
sys.getsizeof lies about containers. You should know lesson 01 and
chapter 04 (functions). Why it matters: the hot spot is almost never
where you guess; profiling replaces guessing with a sorted table.
"""

import cProfile
import io
import pstats
import sys
import tracemalloc

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. A deliberately slow program
# ===========================================================================
section("1. A deliberately slow program")


def parse_line(line):
    return line.split(",")


def is_interesting(fields):
    # Deliberate waste: rebuilds the same set on EVERY call.
    return fields[1] in set(str(i) for i in range(200))


def summarise(lines):
    hits = 0
    for line in lines:
        if is_interesting(parse_line(line)):
            hits += 1
    return hits


LINES = [f"host-{i},{i % 300},{i * 3}" for i in range(3000)]
demo("summarise(LINES)")

# ===========================================================================
# 2. cProfile.run + pstats: find the hot spot
# ===========================================================================
section("2. cProfile.run + pstats: find the hot spot")

# cProfile.run(statement) prints everything; usually too much. Instead
# profile into a Stats object and sort/limit it.
profiler = cProfile.Profile()
profiler.enable()
summarise(LINES)
profiler.disable()

out = io.StringIO()
stats = pstats.Stats(profiler, stream=out)
stats.sort_stats("tottime").print_stats(5)    # top 5 by time INSIDE the function
print("\n".join(out.getvalue().splitlines()[4:14]))
note("Columns: ncalls, tottime (self only), percall, cumtime (incl. callees).",
     "Sort by tottime to find who does the work; by cumtime to find who",
     "CAUSES the work. The genexpr inside is_interesting dominates here.")

# The with-form is tidier (3.8+):
with cProfile.Profile() as prof:
    summarise(LINES[:500])
top = pstats.Stats(prof).sort_stats("cumtime")
demo("top.total_calls > 1000")
note("Shell equivalents:  python3 -m cProfile -s tottime script.py",
     "                    python3 -m cProfile -o out.prof script.py; then",
     "                    python3 -m pstats out.prof  (interactive: sort, stats 10)")

# ===========================================================================
# 3. Fix it, re-profile, compare
# ===========================================================================
section("3. Fix it, re-profile, compare")

INTERESTING = set(str(i) for i in range(200))         # hoisted: built once


def is_interesting_fast(fields):
    return fields[1] in INTERESTING


def summarise_fast(lines):
    return sum(1 for line in lines if is_interesting_fast(parse_line(line)))


with cProfile.Profile() as before:
    summarise(LINES)
with cProfile.Profile() as after:
    summarise_fast(LINES)
calls_before = pstats.Stats(before).total_calls
calls_after = pstats.Stats(after).total_calls
demo("calls_before, calls_after")
demo("summarise_fast(LINES) == summarise(LINES)")
note("Fewer calls is the usual signature of a real fix. Always re-profile:",
     "the second-hottest function is now the hottest.")

# ===========================================================================
# 4. tracemalloc: where does memory go?
# ===========================================================================
section("4. tracemalloc: where does memory go?")

tracemalloc.start()
snap0 = tracemalloc.take_snapshot()
readings = [{"host": f"h{i}", "temp": 40.0 + i % 30} for i in range(20_000)]   # noqa: F841
snap1 = tracemalloc.take_snapshot()
current, peak = tracemalloc.get_traced_memory()
tracemalloc.stop()

for stat in snap1.compare_to(snap0, "lineno")[:2]:
    print(f"  {stat.size_diff / 1024:>8.0f} KiB  {stat.traceback[0].filename.rsplit('/', 1)[-1]}:{stat.traceback[0].lineno}")
demo("peak >= current > 1_000_000")       # readings is still alive, so peak == current
note("compare_to(..., 'lineno') says which source line allocated the bytes.",
     "Use 'traceback' key + tracemalloc.start(25) to see the call chain.")

# ===========================================================================
# 5. sys.getsizeof and its limits
# ===========================================================================
section("5. sys.getsizeof and its limits")

demo("sys.getsizeof(0), sys.getsizeof(2**64)")        # ints grow with magnitude
demo("sys.getsizeof(''), sys.getsizeof('a' * 100)")
demo("sys.getsizeof([]), sys.getsizeof([0] * 1000)")
# The lie: a container's size counts the POINTERS, not the objects pointed at.
inner = ["x" * 1000 for _ in range(10)]
demo("sys.getsizeof(inner)")                            # ~ 10 pointers + header
demo("sys.getsizeof(inner) + sum(sys.getsizeof(s) for s in inner)")
demo("sys.getsizeof(iter(range(10**9)))")                # lazy things are tiny
note("For 'how much does this whole structure cost' walk it recursively",
     "(exercise 1) or use tracemalloc around its construction (section 4).")

# ===========================================================================
# 6. Line-level thinking without line_profiler
# ===========================================================================
section("6. Line-level thinking without line_profiler")

# cProfile is per-function. To see which LINE inside a function is slow,
# either split the function into small named pieces (then cProfile shows
# them), or time the lines by hand once:
import time

def report(lines):
    t = time.perf_counter()
    parsed = [parse_line(l) for l in lines];            t1 = time.perf_counter()
    flagged = [p for p in parsed if is_interesting(p)]; t2 = time.perf_counter()
    return len(flagged), (t1 - t, t2 - t1)

n, (t_parse, t_flag) = report(LINES[:1000])
demo("t_flag > t_parse * 3")
note("The third-party line_profiler (kernprof -l) automates this with a",
     "@profile decorator. For stdlib-only work the split trick is enough.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_deep_size(obj) -> int:
    """
    Return the total bytes of obj INCLUDING everything it contains,
    recursively, for list/tuple/set/dict/str/int/float (other types: just
    getsizeof). Count each distinct object once (track ids) so shared
    objects are not double counted. ex_deep_size(['x' * 100]) must be
    larger than sys.getsizeof(['x' * 100]) by at least 100.
    """
    todo()


def ex_hottest_function(fn) -> str:
    """
    Run fn() under cProfile and return the NAME of the Python function
    with the highest tottime. The check calls a function that spends almost
    all its time in a helper called `_burn`, so the answer is '_burn'.
    Hint: pstats.Stats(prof).stats is a dict keyed by (file, line, name)
    with values (cc, nc, tottime, cumtime, callers).
    """
    todo()


def ex_peak_memory(fn) -> int:
    """
    Return the PEAK bytes traced by tracemalloc while running fn(), making
    sure tracing is stopped afterwards even if fn raises.
    ex_peak_memory(lambda: list(range(200_000))) -> several MB;
    ex_peak_memory(lambda: None) -> under 100_000.
    Hint: tracemalloc.start(); fn(); tracemalloc.get_traced_memory()[1].
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _burn():
    # An explicit loop, so the time lands in THIS frame (a generator
    # expression would be profiled as a separate <genexpr> frame).
    total = 0
    for i in range(60_000):
        total += i * i
    return total


def _driver():
    _burn()
    return [parse_line(l) for l in LINES[:50]]


def _peak_stops_tracing():
    def boom():
        raise RuntimeError("inside fn")
    try:
        ex_peak_memory(boom)
    except RuntimeError:
        pass
    return not tracemalloc.is_tracing()


check("deep_size counts contents", ex_deep_size,
      lambda r: r >= sys.getsizeof(["x" * 100]) + 100, ["x" * 100])
_shared = [("a" * 50,) * 2]          # one string referenced twice
_double_counted = sys.getsizeof(_shared) + sys.getsizeof(_shared[0]) + 2 * sys.getsizeof(_shared[0][0])
check("deep_size: shared object once", lambda: ex_deep_size(_shared) < _double_counted, True)
check("hottest_function", ex_hottest_function, "_burn", _driver)
check("peak_memory: big list", ex_peak_memory, lambda r: r > 1_000_000,
      lambda: list(range(200_000)))
check("peak_memory: tiny", ex_peak_memory, lambda r: r < 100_000, lambda: None)
check("peak_memory: stops tracing after an error", _peak_stops_tracing, True)

summary()
