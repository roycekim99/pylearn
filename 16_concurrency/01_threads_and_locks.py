"""
Threads and locks

A *thread* is a second line of execution inside your program. Threads share
all your variables, which is what makes them handy and what makes them
dangerous. You should know functions and `with` (Chapter 12). In real code
threads let you wait on several slow things at the same time.
"""

import threading
import time

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. start() and join()
# ===========================================================================
section("1. start() and join()")

finished = []

def ping(host, delay):
    time.sleep(delay)                   # stands in for waiting on a network
    finished.append(host)

t = threading.Thread(target=ping, args=("app-01", 0.05))
demo("t.is_alive()")
t.start()                               # returns at once; ping runs alongside
demo("t.is_alive()")
t.join()                                # wait here until it is done
demo("t.is_alive()")
demo("finished")

demo("t.start()")                       # RuntimeError: a thread runs only once

# ===========================================================================
# 2. Waiting overlaps
# ===========================================================================
section("2. Waiting overlaps")

finished.clear()
start = time.perf_counter()
threads = [threading.Thread(target=ping, args=(h, d))
           for h, d in [("slow", 0.15), ("fast", 0.02), ("middle", 0.08)]]
for t in threads:
    t.start()
for t in threads:
    t.join()
elapsed = time.perf_counter() - start

demo("finished")                        # order of finishing, not of starting
demo("elapsed < 0.24")                  # the sleeps add up to 0.25
note("Start them ALL first, then join. start+join inside one loop runs them",
     "one after another and gains nothing.")

# A thread's return value is thrown away. Write results somewhere instead.
# Lesson 02 shows a better way.

# ===========================================================================
# 3. The lost update
# ===========================================================================
section("3. The lost update")

# `count = count + 1` is a read, then a write. Another thread can run between
# them. The Barrier here makes that happen every time: both threads read
# before either one writes.
count = 0
both_have_read = threading.Barrier(2)

def unsafe_add():
    global count
    seen = count
    both_have_read.wait()
    count = seen + 1

pair = [threading.Thread(target=unsafe_add) for _ in range(2)]
for t in pair:
    t.start()
for t in pair:
    t.join()
demo("count")                           # 1, although two threads added 1
note("This is a *race condition*. Without the barrier it still happens, only",
     "rarely and at random, which is much harder to debug.")

# ===========================================================================
# 4. Lock: one at a time
# ===========================================================================
section("4. Lock: one at a time")

count = 0
lock = threading.Lock()

def safe_add(times):
    global count
    for _ in range(times):
        with lock:                      # acquire, and always release
            count += 1

workers = [threading.Thread(target=safe_add, args=(10_000,)) for _ in range(4)]
for t in workers:
    t.start()
for t in workers:
    t.join()
demo("count")
demo("lock.locked()")

# Keep the locked part small. Never sleep or wait for input while holding it.

# ===========================================================================
# 5. Deadlock, and RLock
# ===========================================================================
section("5. Deadlock, and RLock")

# A plain Lock cannot be taken twice, even by the thread that holds it. A
# second `with lock:` here would wait forever. A timeout lets you see it.
with lock:
    demo("lock.acquire(timeout=0.05)")  # False: nobody will ever release it

again = threading.RLock()               # re-entrant: the owner may take it again
with again:
    with again:
        print("  RLock taken twice by the same thread")
note("Two locks taken in opposite orders by two threads also deadlock.",
     "Rule: when you need several locks, always take them in the same order.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_run_all(jobs: list) -> None:
    """
    jobs is a list of zero-argument functions. Run every one in its own
    thread, all at the same time, and return after all have finished.
    """
    todo()


def ex_collect(fn, items: list) -> list:
    """
    Call fn(item) in one thread per item, all at the same time. Return the
    results in the order of items, not the order of finishing.
    Hint: make a list of the right size first and let each thread fill a slot.
    """
    todo()


def ex_counter():
    """
    Return an object with a method add() and an attribute value (starts at 0)
    that stays correct when many threads call add(). Define the class inside
    this function and use a Lock.
    """
    todo()


def ex_take_both(first, second, action):
    """
    first and second are Locks. Call action() while holding both and return
    its result. Two threads may call this with the locks in opposite order,
    so always take them in one fixed order.
    Hint: sorted(..., key=id).
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _meet(n):
    """n jobs that each wait for all the others: serial running cannot pass."""
    gate, seen = threading.Barrier(n, timeout=1), []
    def job():
        gate.wait()
        seen.append(1)
    ex_run_all([job] * n)
    return len(seen)

def _collect_overlapping():
    gate = threading.Barrier(3, timeout=1)
    def slow_double(x):
        gate.wait()
        time.sleep(x / 100)
        return x * 2
    return ex_collect(slow_double, [3, 1, 2])

def _hammer():
    counter = ex_counter()
    def many():
        for _ in range(2000):
            counter.add()
    threads = [threading.Thread(target=many) for _ in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return counter.value

def _opposite_orders():
    a, b, results = threading.Lock(), threading.Lock(), []
    def use(x, y):
        for _ in range(50):
            results.append(ex_take_both(x, y, lambda: "ok"))
    threads = [threading.Thread(target=use, args=pair, daemon=True) for pair in [(a, b), (b, a)]]
    use(a, b)                       # one call here first, so a TODO shows as TODO
    for t in threads:
        t.start()
    for t in threads:
        t.join(timeout=1)
    return len(results)


check("run_all overlaps", _meet, 3, 3)
check("collect keeps order", _collect_overlapping, [6, 2, 4])
check("counter under threads", _hammer, 8000)
check("take_both result", lambda: ex_take_both(threading.Lock(), threading.Lock(), lambda: 7), 7)
check("take_both no deadlock", _opposite_orders, 150)

summary()
