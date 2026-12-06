"""
Queues and thread pools

Starting threads by hand gets old fast. A queue passes work between threads
safely, and a pool from concurrent.futures manages the threads for you. You
should have done lesson 01. In real code a pool is usually the first thing
to try when you have many slow, independent jobs.
"""

import queue
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. queue.Queue: a safe hand-over point
# ===========================================================================
section("1. queue.Queue: a safe hand-over point")

q = queue.Queue()
q.put("app-01")
q.put("build-01")
demo("q.get()")                         # first in, first out
demo("q.get()")
demo("q.get(timeout=0.01)")             # raises Empty after waiting

# ===========================================================================
# 2. A worker that eats from a queue
# ===========================================================================
section("2. A worker that eats from a queue")

jobs, done = queue.Queue(), []
STOP = None                             # a *sentinel*: "no more work"

def worker():
    while (job := jobs.get()) is not STOP:
        done.append(job.upper())

t = threading.Thread(target=worker)
t.start()
for name in ["logs", "backup", "report"]:
    jobs.put(name)
jobs.put(STOP)                          # one sentinel per worker
t.join()
demo("done")
note("The Queue does its own locking, so you wrote none.",
     "queue.Queue(maxsize=10) also makes a fast producer wait for a slow worker.",
     "Python waits for your threads before it exits. A thread made with",
     "daemon=True is cut off instead, so do not give one a file to write.")

# ===========================================================================
# 3. Event: one thread signals another
# ===========================================================================
section("3. Event: one thread signals another")

ready = threading.Event()
seen = []

def waiter():
    ready.wait(timeout=1)               # sleeps until someone calls set()
    seen.append("go")

t = threading.Thread(target=waiter)
t.start()
demo("seen")
ready.set()
t.join()
demo("seen")

# ===========================================================================
# 4. ThreadPoolExecutor: submit and result
# ===========================================================================
section("4. ThreadPoolExecutor: submit and result")

def check_host(name, delay):
    time.sleep(delay)
    if name == "storage-01":
        raise ConnectionError(f"{name} did not answer")
    return f"{name} ok"

# The `with` block waits for all submitted work before it ends.
with ThreadPoolExecutor(max_workers=3) as pool:
    future = pool.submit(check_host, "app-01", 0.03)
    demo("future.done()")
    demo("future.result()")             # waits, then hands you the return value
    bad = pool.submit(check_host, "storage-01", 0.01)
    demo("bad.result()")                # the worker's exception comes out here

note("If you never call result(), the exception is never shown. That is the",
     "most common way a thread pool hides a bug.")

# ===========================================================================
# 5. map and as_completed
# ===========================================================================
section("5. map and as_completed")

names = ["slow", "quick", "middle"]
delays = [0.12, 0.02, 0.06]

with ThreadPoolExecutor(max_workers=3) as pool:
    # map gives results in the order of the inputs.
    demo("list(pool.map(check_host, names, delays))")

    # as_completed gives futures in the order they finish.
    futures = {pool.submit(check_host, n, d): n for n, d in zip(names, delays)}
    for f in as_completed(futures):
        print(f"  finished: {futures[f]}")

# ===========================================================================
# 6. Timeouts and pool size
# ===========================================================================
section("6. Timeouts and pool size")

with ThreadPoolExecutor(max_workers=1) as pool:
    long_job = pool.submit(time.sleep, 0.1)
    queued = pool.submit(time.sleep, 0.1)
    demo("long_job.result(timeout=0.01)")   # TimeoutError: you stop waiting...
    demo("long_job.running()")              # ...but the work carries on
    demo("queued.cancel()")                 # work that has not started can be cancelled
note("A thread cannot be killed from outside. A timeout only ends YOUR wait.",
     "For waiting work, 5 to 50 threads is a normal range. Measure.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_drain(q) -> list:
    """
    Take items from the queue until you get None, and return them as a list
    (without the None).
    """
    todo()


def ex_pool_map(fn, items: list) -> list:
    """
    Run fn over items in a ThreadPoolExecutor with 3 workers and return the
    results in input order.
    """
    todo()


def ex_ok_and_failed(fn, items: list) -> tuple:
    """
    Run fn(item) for every item in a pool of 3 threads. Return
    (sorted results of the calls that worked, number of calls that raised).
    """
    todo()


def ex_finish_order(delays: list) -> list:
    """
    Submit one time.sleep(d) job per delay, all running at once, and return
    the delays in the order the jobs finished. Hint: as_completed.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _queue_of(*items):
    q = queue.Queue()
    for item in items:
        q.put(item)
    return q

def _overlap():
    gate = threading.Barrier(3, timeout=1)
    def job(x):
        gate.wait()
        return x + 1
    return ex_pool_map(job, [1, 2, 3])

def _picky(x):
    if x < 0:
        raise ValueError("negative")
    return x * 10


check("drain", ex_drain, ["a", "b"], _queue_of("a", "b", None))
check("drain empty", ex_drain, [], _queue_of(None))
check("pool_map overlaps", _overlap, [2, 3, 4])
check("ok_and_failed", ex_ok_and_failed, ([10, 30], 2), _picky, [3, -1, 1, -2])
check("finish_order", ex_finish_order, [0.01, 0.06, 0.12], [0.12, 0.01, 0.06])

summary()
