"""
async basics: waiting for many things at once

A function written `async def` is a coroutine. It can pause at `await` and let
another one run. You should know functions (Chapter 04). Ten calls that each
wait one second can then finish in about one second instead of ten.
"""

import asyncio
import time

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. A coroutine does nothing until it is run
# ===========================================================================
section("1. A coroutine does nothing until it is run")


async def fetch(name: str, seconds: float) -> str:
    await asyncio.sleep(seconds)          # stands in for a slow server
    return f"{name} done"


waiting = fetch("alpha", 0.01)
demo("type(waiting).__name__")            # nothing ran yet
demo("asyncio.run(waiting)")              # run() starts the event loop

# ===========================================================================
# 2. One after another, or together
# ===========================================================================
section("2. One after another, or together")


async def one_by_one():
    return [await fetch("a", 0.05), await fetch("b", 0.05), await fetch("c", 0.05)]


async def together():
    # gather starts them all, waits for all, and keeps your order.
    return await asyncio.gather(fetch("a", 0.05), fetch("b", 0.05), fetch("c", 0.05))


for job in (one_by_one, together):
    started = time.perf_counter()
    result = asyncio.run(job())
    print(f"  {job.__name__:<11} {time.perf_counter() - started:.2f}s  {result}")

# ===========================================================================
# 3. The mistake that stops everything
# ===========================================================================
section("3. The mistake that stops everything")

# time.sleep (or any slow normal call) blocks the whole loop, so nothing else
# can run. Use the async version, or push the call to a thread:
async def old_library_call():
    return await asyncio.to_thread(time.sleep, 0.01)


demo("asyncio.run(old_library_call())")
note("Chapter 16 covers threads and processes. Async is one thread taking turns.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

async def ex_double_later(n: int) -> int:
    """Sleep 0.01 seconds with asyncio.sleep, then return n * 2."""
    todo()


async def ex_fetch_all(names: list) -> list:
    """
    Call fetch(name, 0.05) for every name, all at the same time, and return the
    results in order. ex_fetch_all(["x"]) -> ['x done']
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def timed(names):
    started = time.perf_counter()
    result = asyncio.run(ex_fetch_all(names))
    return result, time.perf_counter() - started < 0.2


check("double_later", lambda: asyncio.run(ex_double_later(4)), 8)
check("fetch_all", lambda: asyncio.run(ex_fetch_all(["x", "y"])), ["x done", "y done"])
check("fetch_all empty", lambda: asyncio.run(ex_fetch_all([])), [])
check("fetch_all is concurrent", timed, ([f"{i} done" for i in range(10)], True),
      [str(i) for i in range(10)])
summary()
