"""
asyncio: many waits in one thread

With `async` and `await`, one thread juggles many jobs that spend their time
waiting. Each job says where it is willing to pause. You should have done
Chapter 10 (generators) and lesson 02. In real code this is how web servers
and network tools handle thousands of connections.
"""

import asyncio
import time

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Coroutines do nothing until awaited
# ===========================================================================
section("1. Coroutines do nothing until awaited")

async def fetch(host, delay):
    await asyncio.sleep(delay)          # stands in for a network reply
    return f"{host} ok"

# Calling an async function builds a *coroutine object*. Nothing has run.
coro = fetch("app-01", 0.01)
demo("type(coro).__name__")
# asyncio.run starts an *event loop*, runs the coroutine and closes the loop.
demo("asyncio.run(coro)")

# ===========================================================================
# 2. await in a row is still one at a time
# ===========================================================================
section("2. await in a row is still one at a time")

async def in_a_row():
    a = await fetch("app-01", 0.05)
    b = await fetch("build-01", 0.05)
    return [a, b]

async def together():
    return await asyncio.gather(fetch("app-01", 0.05), fetch("build-01", 0.05))

def timed(make_coro):
    start = time.perf_counter()
    asyncio.run(make_coro())
    return time.perf_counter() - start

demo("timed(in_a_row) >= 0.09")
demo("timed(together) < 0.09")
demo("asyncio.run(together())")         # results in the order you listed them

# ===========================================================================
# 3. Tasks: start now, collect later
# ===========================================================================
section("3. Tasks: start now, collect later")

order = []

async def step(name, delay):
    order.append(f"{name} start")
    await asyncio.sleep(delay)
    order.append(f"{name} end")
    return name

async def two_tasks():
    slow = asyncio.create_task(step("slow", 0.05))
    quick = asyncio.create_task(step("quick", 0.01))
    order.append("both scheduled")
    return await slow, await quick

demo("asyncio.run(two_tasks())")
demo("order")
note("Nothing ran until two_tasks reached an await. Switching only happens",
     "at an await, so you can see every point where another task can cut in.")

# ===========================================================================
# 4. TaskGroup and errors
# ===========================================================================
section("4. TaskGroup and errors")

async def broken():
    await asyncio.sleep(0.01)
    raise ConnectionError("storage-01 refused")

# A TaskGroup (3.11+) waits for all its tasks. If one fails, it cancels the
# others and raises an ExceptionGroup, which you catch with `except*`.
async def grouped():
    messages = []
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(broken())
            patient = tg.create_task(fetch("app-01", 1))
    except* ConnectionError as group:
        messages = [str(e) for e in group.exceptions]   # no `return` allowed in here
    return messages, patient.cancelled()

demo("asyncio.run(grouped())")
note("gather(..., return_exceptions=True) hands errors back as results instead.")

# ===========================================================================
# 5. Timeouts cancel the work
# ===========================================================================
section("5. Timeouts cancel the work")

async def impatient():
    try:
        async with asyncio.timeout(0.02):          # 3.11+
            await fetch("slow-host", 1)
    except TimeoutError:
        return "gave up"

demo("asyncio.run(impatient())")
note("Unlike a thread, a task really can be stopped: it gets CancelledError",
     "at the await where it is paused.")

# ===========================================================================
# 6. Never block the loop
# ===========================================================================
section("6. Never block the loop")

async def rude(delay):
    time.sleep(delay)                   # blocks the only thread: nobody else runs

async def polite(delay):
    await asyncio.to_thread(time.sleep, delay)     # wait in a helper thread

async def two_of(fn):
    await asyncio.gather(fn(0.05), fn(0.05))

demo("timed(lambda: two_of(rude)) >= 0.09")
demo("timed(lambda: two_of(polite)) < 0.09")
note("Ordinary blocking calls (time.sleep, a slow file read, a non-async",
     "library) freeze every task. Use the async version, or asyncio.to_thread.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_run(coro_fn, x):
    """
    coro_fn is an async function of one argument. Run coro_fn(x) from
    ordinary code and return its result.
    """
    todo()


async def ex_gather_all(fn, items: list) -> list:
    """
    Await fn(item) for all items at the same time and return the results in
    input order.
    """
    todo()


async def ex_with_deadline(coro, seconds: float):
    """
    Await coro, but if it takes longer than `seconds`, return None.
    """
    todo()


async def ex_first_done(coros: list):
    """
    Start all coroutines and return the result of whichever finishes first,
    cancelling the rest. Look up asyncio.wait and FIRST_COMPLETED.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

async def _double(x):
    await asyncio.sleep(0)
    return x * 2

async def _gather_overlapping():
    gate = asyncio.Barrier(3)
    async def job(x):
        await asyncio.wait_for(gate.wait(), 1)
        return x * 10
    return await ex_gather_all(job, [1, 2, 3])

def _go(make_coro):
    """Run an async exercise. A fresh coroutine is made inside the loop."""
    async def main():
        return await make_coro()
    return asyncio.run(main())


def _deadline(coro, seconds):
    try:
        return _go(lambda: ex_with_deadline(coro, seconds))
    finally:
        coro.close()                # tidy up if the exercise never awaited it

def _race():
    coros = [asyncio.sleep(1, "slow"), asyncio.sleep(0.01, "quick")]
    try:
        return _go(lambda: ex_first_done(coros))
    finally:
        for c in coros:
            c.close()


check("run", ex_run, 8, _double, 4)
check("gather_all", lambda: _go(_gather_overlapping), [10, 20, 30])
check("deadline met", lambda: _deadline(_double(2), 1), 4)
check("deadline missed", lambda: _deadline(asyncio.sleep(1, "late"), 0.02), None)
check("first_done", _race, "quick")

summary()
