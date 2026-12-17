"""
request ids: following one request through the logs

A server handles many requests at once, so their log lines mix together. You
should have done lesson 1 and Chapter 40 lesson 1. A ContextVar holds a value
that each async task sees separately, which is where the request id goes.
"""

import asyncio
import contextvars
import io
import json
import logging
import sys
import time

from toolkit import section, note, demo, todo, check, summary, exercises_block

request_id: contextvars.ContextVar[str] = contextvars.ContextVar("request_id", default="-")

# ===========================================================================
# 1. A filter adds the id to every line
# ===========================================================================
section("1. A filter adds the id to every line")


class AddRequestId(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        record.request_id = request_id.get()
        return True                        # True keeps the record


def make_logger(name: str, stream) -> logging.Logger:
    handler = logging.StreamHandler(stream)
    handler.setFormatter(logging.Formatter("%(request_id)s %(message)s"))
    handler.addFilter(AddRequestId())
    log = logging.getLogger(name)
    log.handlers[:] = [handler]
    log.setLevel(logging.INFO)
    log.propagate = False
    return log


log = make_logger("api", sys.stdout)


async def handle(name: str, wait: float):
    request_id.set(name)
    log.info("started")
    await asyncio.sleep(wait)              # other requests run here
    log.info("finished")                   # still the right id


async def two_at_once():
    await asyncio.gather(handle("req-a", 0.02), handle("req-b", 0.01))


asyncio.run(two_at_once())
demo("request_id.get()")                   # changes inside a task stay inside it

# ===========================================================================
# 2. Timing a block
# ===========================================================================
section("2. Timing a block")

started = time.perf_counter()              # a clock made for measuring
time.sleep(0.02)
print(f"  that took {(time.perf_counter() - started) * 1000:.0f} ms")
note("Put the duration in the log line and you can find slow requests later.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

async def ex_with_id(name: str, work):
    """
    Set request_id to name, await work(), and put the old value back even if
    work raises. Return what work returned. Hint: set() returns a token.
    """
    todo()


def ex_timed(function, clock=time.perf_counter) -> tuple:
    """Return (result of function(), seconds it took according to clock)."""
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def with_id():
    async def work():
        return request_id.get()

    async def boom():
        raise ValueError

    async def main():
        inside = await ex_with_id("x1", work)
        try:
            await ex_with_id("x2", boom)
        except ValueError:
            pass
        return inside, request_id.get()

    return asyncio.run(main())


check("with_id", with_id, ("x1", "-"))
check("timed", lambda: ex_timed(lambda: "r", iter([10.0, 12.5]).__next__), ("r", 2.5))
summary()
