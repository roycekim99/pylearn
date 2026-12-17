"""
Choosing: threads, processes or asyncio

The same job done several ways, how to limit how much runs at once, and a
short set of questions that picks the tool. You should have done lessons
01-05. In real code take care over this choice, because it is hard to change
later.
"""

import asyncio
import threading
import time
from concurrent.futures import ThreadPoolExecutor

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. One waiting job, three ways
# ===========================================================================
section("1. One waiting job, three ways")

HOSTS = ["app-01", "build-01", "storage-01", "gateway-01", "hv-01"]
DELAY = 0.04

def check_host(host):
    time.sleep(DELAY)
    return f"{host} ok"

async def check_host_async(host):
    await asyncio.sleep(DELAY)
    return f"{host} ok"

def serial():
    return [check_host(h) for h in HOSTS]

def threaded():
    with ThreadPoolExecutor(max_workers=len(HOSTS)) as pool:
        return list(pool.map(check_host, HOSTS))

def with_asyncio():
    async def main():
        return await asyncio.gather(*(check_host_async(h) for h in HOSTS))
    return asyncio.run(main())

demo("serial() == threaded() == with_asyncio()")
for fn in (serial, threaded, with_asyncio):
    start = time.perf_counter()
    fn()
    print(f"  {fn.__name__:<13} {time.perf_counter() - start:.2f} s")

# ===========================================================================
# 2. Limit how much runs at once
# ===========================================================================
section("2. Limit how much runs at once")

# A *semaphore* is a lock that lets N holders in. Use it so you do not open
# 500 connections to a machine that can take 5.
async def limited(limit):
    gate = asyncio.Semaphore(limit)
    running = peak = 0

    async def one(host):
        nonlocal running, peak
        async with gate:
            running += 1
            peak = max(peak, running)
            await asyncio.sleep(0.01)
            running -= 1

    await asyncio.gather(*(one(h) for h in HOSTS))
    return peak

demo("asyncio.run(limited(2))")
demo("asyncio.run(limited(10))")
note("threading.Semaphore does the same for threads. A pool's max_workers is",
     "a limit too, and often the only one you need.")

# ===========================================================================
# 3. Mixing: blocking code inside asyncio
# ===========================================================================
section("3. Mixing: blocking code inside asyncio")

# You rarely get to pick one tool for a whole program. An async program can
# push an ordinary function into a thread pool and await it.
async def mixed():
    loop = asyncio.get_running_loop()
    with ThreadPoolExecutor(max_workers=2) as pool:
        old = loop.run_in_executor(pool, check_host, "app-01")
        new = check_host_async("build-01")
        return await asyncio.gather(old, new)

demo("asyncio.run(mixed())")
note("Give run_in_executor a ProcessPoolExecutor to do the same with heavy",
     "computing (and keep the __main__ guard from lesson 04).")

# ===========================================================================
# 4. The questions to ask
# ===========================================================================
section("4. The questions to ask")

TABLE = [
    ("one job, or fast enough already", "plain code"),
    ("heavy computing in Python",       "processes"),
    ("waiting, with ordinary libraries", "thread pool"),
    ("waiting, thousands at once, async libraries", "asyncio"),
]
for situation, tool in TABLE:
    print(f"  {situation:<45} -> {tool}")
note("Start with plain code. Measure (Chapter 18). Add the smallest tool",
     "that fixes the slow part.",
     "asyncio only pays off if the libraries you call are async as well.",
     "The hard part of threads is shared data. Of processes: startup and",
     "copying. Of asyncio: one blocking call freezes everything.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_pick(computing: bool, jobs: int, async_library: bool) -> str:
    """
    Return "plain code" if jobs <= 1, otherwise "processes" if computing,
    otherwise "asyncio" if async_library, otherwise "thread pool".
    """
    todo()


async def ex_limited_gather(fn, items: list, limit: int) -> list:
    """
    Await fn(item) for all items, with at most `limit` running at once.
    Results in input order.
    """
    todo()


def ex_limited_threads(fn, items: list, limit: int) -> list:
    """
    The same with threads: call fn(item) for all items with at most `limit`
    running at once, results in input order.
    """
    todo()


async def ex_both_worlds(blocking_fn, async_fn, x) -> tuple:
    """
    Run blocking_fn(x) (an ordinary function) and async_fn(x) (a coroutine
    function) at the same time. Return both results as a tuple.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _async_peak():
    state = {"now": 0, "peak": 0}
    async def job(x):
        state["now"] += 1
        state["peak"] = max(state["peak"], state["now"])
        await asyncio.sleep(0.01)
        state["now"] -= 1
        return x
    async def main():
        return await ex_limited_gather(job, [1, 2, 3, 4, 5], 2)
    return asyncio.run(main()), state["peak"]

def _thread_peak():
    state, lock = {"now": 0, "peak": 0}, threading.Lock()
    def job(x):
        with lock:
            state["now"] += 1
            state["peak"] = max(state["peak"], state["now"])
        time.sleep(0.02)
        with lock:
            state["now"] -= 1
        return x
    return ex_limited_threads(job, [1, 2, 3, 4, 5], 2), state["peak"]

def _both():
    gate = threading.Barrier(2, timeout=1)
    def blocking(x):
        gate.wait()
        return x + 1
    async def friendly(x):
        await asyncio.to_thread(gate.wait)
        return x + 2
    async def main():
        return await ex_both_worlds(blocking, friendly, 10)
    return asyncio.run(main())


check("pick one job", ex_pick, "plain code", True, 1, True)
check("pick computing", ex_pick, "processes", True, 8, False)
check("pick asyncio", ex_pick, "asyncio", False, 5000, True)
check("pick threads", ex_pick, "thread pool", False, 20, False)
check("limited_gather", _async_peak, ([1, 2, 3, 4, 5], 2))
check("limited_threads", _thread_peak, ([1, 2, 3, 4, 5], 2))
check("both_worlds", _both, (11, 12))

summary()
