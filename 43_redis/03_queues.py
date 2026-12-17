"""
queues: handing work to another program

A list in Redis works as a queue: one program pushes jobs on the right, a
worker pops them from the left. You should have done lessons 1 and 2. This is
how a web request can return at once while slow work happens elsewhere.
"""

import json
import os

from fake_redis import FakeRedis
from toolkit import section, note, demo, todo, check, summary, exercises_block, need, skip

# ===========================================================================
# 1. Push and pop
# ===========================================================================
section("1. Push and pop")

r = FakeRedis()
r.rpush("jobs", "resize", "email")
demo("r.llen('jobs')")
demo("r.lpop('jobs')")                   # first in, first out
demo("r.lpop('jobs')")
demo("r.lpop('jobs')")                   # empty -> None
note("A real worker uses blpop, which waits for a job instead of returning None.")

# ===========================================================================
# 2. Jobs that fail
# ===========================================================================
section("2. Jobs that fail")


def work(r, handler, max_tries: int = 2) -> None:
    while (raw := r.lpop("jobs")) is not None:
        job = json.loads(raw)
        try:
            handler(job["name"])
        except ValueError as error:
            job["tries"] += 1
            queue = "jobs" if job["tries"] < max_tries else "dead"
            r.rpush(queue, json.dumps(job))
            print(f"  {job['name']} failed ({error}), moved to {queue}")


def handler(name: str) -> None:
    if name == "broken":
        raise ValueError("cannot do that")
    print(f"  did {name}")


for name in ("resize", "broken", "email"):
    r.rpush("jobs", json.dumps({"name": name, "tries": 0}))
work(r, handler)
demo("r.llen('dead')")                   # kept for a person to look at

# ===========================================================================
# 3. A real server
# ===========================================================================
section("3. A real server")

redis = need("redis")
url = os.environ.get("PYLEARN_REDIS_URL")
if redis and url:
    try:
        live = redis.Redis.from_url(url, decode_responses=True, socket_connect_timeout=3)
        live.set("pylearn:demo", "hello", ex=10)
        print(" ", live.get("pylearn:demo"), "expires in", live.ttl("pylearn:demo"), "s")
    except redis.RedisError as error:
        skip("live Redis", f"could not use the server ({type(error).__name__})")
elif redis:
    skip("live Redis", "set PYLEARN_REDIS_URL to try it")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_enqueue(r, queue: str, payload: dict) -> int:
    """Push payload as JSON and return the new length of the queue."""
    todo()


def ex_drain(r, queue: str) -> list:
    """Pop every job from the queue, oldest first, decoded from JSON."""
    todo()


def ex_priority_pop(r, queues: list):
    """
    Pop one value from the first queue in `queues` that has one and return
    (queue name, value). Return None if all are empty.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def round_trip():
    r = FakeRedis()
    lengths = [ex_enqueue(r, "q", {"n": 1}), ex_enqueue(r, "q", {"n": 2})]
    return lengths, ex_drain(r, "q"), ex_drain(r, "q")


def priority():
    r = FakeRedis()
    r.rpush("low", "l1")
    r.rpush("high", "h1")
    return [ex_priority_pop(r, ["high", "low"]) for _ in range(3)]


check("enqueue and drain", round_trip, ([1, 2], [{"n": 1}, {"n": 2}], []))
check("priority_pop", priority, [("high", "h1"), ("low", "l1"), None])
summary()
