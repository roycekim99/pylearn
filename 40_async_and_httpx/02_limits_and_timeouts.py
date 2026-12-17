"""
limits and timeouts: being polite and not hanging

Starting 500 requests at once gets you rate limited, and one silent server can
hold your program forever. You should have done lesson 1. A semaphore sets how
many run together, and a timeout sets how long you wait.
"""

import asyncio

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. A semaphore is a fixed number of seats
# ===========================================================================
section("1. A semaphore is a fixed number of seats")


async def limited_demo() -> int:
    seats = asyncio.Semaphore(2)
    running = peak = 0

    async def work():
        nonlocal running, peak
        async with seats:                 # waits here until a seat is free
            running += 1
            peak = max(peak, running)
            await asyncio.sleep(0.01)
            running -= 1

    await asyncio.gather(*(work() for _ in range(6)))
    return peak


demo("asyncio.run(limited_demo())")       # never more than 2

# ===========================================================================
# 2. Timeouts
# ===========================================================================
section("2. Timeouts")


async def slow():
    await asyncio.sleep(10)


async def give_up() -> str:
    try:
        async with asyncio.timeout(0.02): # 3.11+
            await slow()
    except TimeoutError:
        return "gave up"
    return "finished"


demo("asyncio.run(give_up())")
note("The slow task is cancelled for you, so it does not keep running.")

# ===========================================================================
# 3. When one of many fails
# ===========================================================================
section("3. When one of many fails")


async def job(n: int) -> int:
    await asyncio.sleep(0.01)
    if n == 2:
        raise ValueError("bad job 2")
    return n


# By default gather raises the first error. return_exceptions=True hands you
# every outcome instead, so one bad item does not lose the rest.
async def all_outcomes():
    return await asyncio.gather(job(1), job(2), job(3), return_exceptions=True)


demo("asyncio.run(all_outcomes())")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

async def ex_map_limited(fn, items: list, limit: int) -> list:
    """
    Await fn(item) for every item with at most `limit` running at once.
    Return the results in the order of `items`.
    """
    todo()


async def ex_within(coroutine, seconds: float, default=None):
    """
    Return the coroutine's result, or `default` if it takes over `seconds`.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def run_limited(limit):
    running = peak = 0

    async def fn(x):
        nonlocal running, peak
        running += 1
        peak = max(peak, running)
        await asyncio.sleep(0.01)
        running -= 1
        return x * 10

    result = asyncio.run(ex_map_limited(fn, [1, 2, 3, 4, 5], limit))
    return result, peak


check("map_limited 2", run_limited, ([10, 20, 30, 40, 50], 2), 2)
check("map_limited 5", run_limited, ([10, 20, 30, 40, 50], 5), 5)


def run_within(sleep, timeout, default=None):
    coroutine = asyncio.sleep(sleep, "ok")
    try:
        return asyncio.run(ex_within(coroutine, timeout, default))
    finally:
        coroutine.close()                 # tidy up if it was never awaited


check("within fast", run_within, "ok", 0, 1)
check("within slow", run_within, "late", 5, 0.02, "late")
summary()
