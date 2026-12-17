"""
The GIL: why threads do not speed up pure Python math

CPython, the usual Python, has a *global interpreter lock*: only one thread
runs Python code at a time. You should have done lessons 01-02. In real
code this decides whether adding threads makes your program faster, or only
more complicated.
"""

import hashlib
import sys
import sysconfig
import threading
import time
from concurrent.futures import ThreadPoolExecutor

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. What the lock is
# ===========================================================================
section("1. What the lock is")

# Think of one talking stick in a meeting. Every thread may exist, but only
# the one holding the stick runs Python code. CPython passes it around often.
demo("sys.getswitchinterval()")         # seconds a thread may keep it when others wait
note("The lock protects Python's own internals. It does NOT make your code",
     "safe: the stick can move between reading a value and writing it back",
     "(the lost update from lesson 01).")

# ===========================================================================
# 2. Waiting releases the lock
# ===========================================================================
section("2. Waiting releases the lock")

def timed(fn):
    start = time.perf_counter()
    fn()
    return time.perf_counter() - start

def four_waits_in_threads():
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(time.sleep, [0.05] * 4))

wait_time = timed(four_waits_in_threads)
demo("wait_time < 0.15")                # four 0.05 s waits, done together
note("sleep, file reads and network calls let go of the GIL while they wait.",
     "That is why threads are good at waiting work.")

# ===========================================================================
# 3. Computing does not
# ===========================================================================
section("3. Computing does not")

def count_primes(limit):
    return sum(1 for n in range(2, limit)
               if all(n % d for d in range(2, int(n ** 0.5) + 1)))

LIMIT = 30_000

def one_after_another():
    return [count_primes(LIMIT) for _ in range(4)]

def in_four_threads():
    with ThreadPoolExecutor(max_workers=4) as pool:
        return list(pool.map(count_primes, [LIMIT] * 4))

demo("one_after_another() == in_four_threads()")
print(f"  one after another : {timed(one_after_another):.2f} s")
print(f"  four threads      : {timed(in_four_threads):.2f} s")
note("With the GIL the two times are close, and threads can even be slower.",
     "Four cores do not help: the threads take turns.",
     "Your numbers change from run to run. Run it twice.")

# ===========================================================================
# 4. C code can step outside
# ===========================================================================
section("4. C code can step outside")

# Code written in C may release the GIL while it works. hashlib does so for
# large inputs, and so do many number libraries.
blob = b"x" * 1_000_000

def digest(_):
    return hashlib.sha256(blob).hexdigest()[:12]

with ThreadPoolExecutor(max_workers=4) as pool:
    digests = list(pool.map(digest, range(4)))
demo("len(set(digests))")
note("So 'threads never help with CPU work' is too strong. It is true for",
     "loops written in Python.")

# ===========================================================================
# 5. Free-threaded builds
# ===========================================================================
section("5. Free-threaded builds")

# Python 3.13 added a second kind of build that can run without the GIL. In
# 3.13 the docs call it experimental, it is not what you get by default, and
# single-threaded code runs slower on it. Check the docs for your version:
# https://docs.python.org/3/howto/free-threading-python.html
demo("sys.version_info[:2]")
demo("bool(sysconfig.get_config_var('Py_GIL_DISABLED'))")   # True on such a build

def gil_is_on():
    # sys._is_gil_enabled exists from 3.13. Older versions always have the GIL.
    probe = getattr(sys, "_is_gil_enabled", None)
    return True if probe is None else probe()

demo("gil_is_on()")
note("Without the GIL, threads can compute in parallel, and race conditions",
     "get more chances to bite. Your locks matter in both builds.")

# ===========================================================================
# 6. Which work are you doing?
# ===========================================================================
section("6. Which work are you doing?")

# Compare time on the processor with time on the wall clock. A job that
# mostly waits uses very little processor time.
def cpu_share(fn):
    wall, cpu = time.perf_counter(), time.process_time()
    fn()
    return (time.process_time() - cpu) / (time.perf_counter() - wall)

demo("cpu_share(lambda: time.sleep(0.1)) < 0.5")
demo("cpu_share(lambda: count_primes(60_000)) > 0.5")   # can fail on a very busy machine
note("Waiting work: threads or asyncio. Computing work: processes (lesson 04),",
     "or a library that does the loop in C.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_gil_label() -> str:
    """
    Return "GIL on" or "GIL off" for the Python running this file. It must
    not crash on 3.12, which has no sys._is_gil_enabled.
    """
    todo()


def ex_elapsed(fn) -> tuple:
    """
    Run fn() and return (its result, seconds on the wall clock) using
    time.perf_counter.
    """
    todo()


def ex_kind_of_work(fn) -> str:
    """
    Run fn() once. Return "waiting" if processor time was less than half of
    wall time, otherwise "computing".
    ex_kind_of_work(lambda: time.sleep(0.05)) -> "waiting".
    """
    todo()


def ex_wait_together(delays: list) -> float:
    """
    Sleep for every delay at the same time, using threads, and return the
    total wall time. It should be close to the longest delay, not the sum.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _spin():
    end = time.process_time() + 0.1
    while time.process_time() < end:
        pass


check("gil_label", ex_gil_label, "GIL on" if gil_is_on() else "GIL off")
check("elapsed", ex_elapsed, lambda r: r[0] == "done" and 0.015 < r[1] < 0.5,
      lambda: time.sleep(0.02) or "done")
check("kind: waiting", ex_kind_of_work, "waiting", lambda: time.sleep(0.05))
check("kind: computing", ex_kind_of_work, "computing", _spin)
check("wait_together", ex_wait_together, lambda s: 0.09 < s < 0.25, [0.1, 0.1, 0.1])

summary()
