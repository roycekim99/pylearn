"""
caching and rate limits: the two jobs Redis gets most

A cache keeps an answer so you do not compute it twice, and a rate limit
counts requests in a window of time. You should have done lesson 1. In an LLM
service a cache hit saves a model call and a limit caps the bill.
"""

import hashlib
import json

from fake_redis import Clock, FakeRedis
from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Cache aside
# ===========================================================================
section("1. Cache aside")

calls = []


def slow_answer(question: str) -> str:
    calls.append(question)               # count how often the real work runs
    return question.upper()


def cached(r, question: str) -> str:
    # Hash the input so long or odd text still makes a short, safe key.
    key = "answer:" + hashlib.sha256(question.encode()).hexdigest()[:16]
    hit = r.get(key)
    if hit is not None:
        return json.loads(hit)
    value = slow_answer(question)
    r.set(key, json.dumps(value), ex=300)   # always expire, or it goes stale forever
    return value


r = FakeRedis()
demo("cached(r, 'hi'), cached(r, 'hi'), cached(r, 'yo')")
demo("calls")                            # 'hi' was computed once

# ===========================================================================
# 2. A fixed window rate limit
# ===========================================================================
section("2. A fixed window rate limit")


def allowed(r, user: str, limit: int = 3, window: int = 60) -> bool:
    key = f"rate:{user}"
    count = r.incr(key)
    if count == 1:
        r.expire(key, window)            # the first request starts the window
    return count <= limit


clock = Clock()
r = FakeRedis(clock)
demo("[allowed(r, 'ada') for _ in range(4)]")
clock.now += 61
demo("allowed(r, 'ada')")                # a new window
note("On a real server send incr and expire together (a transaction), so a",
     "crash between them cannot leave a counter that never expires.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_get_or_compute(r, key: str, compute, seconds: int):
    """
    Return the JSON value stored at key. If there is none, call compute(),
    store the result as JSON for `seconds`, and return it.
    """
    todo()


def ex_spend(r, team: str, tokens: int, budget: int) -> bool:
    """
    The key spent:<team> holds tokens used. If adding `tokens` stays within
    `budget`, save the new total and return True. Else change nothing and
    return False.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def computed():
    clock = Clock()
    r = FakeRedis(clock)
    made = []

    def compute():
        made.append(1)
        return {"n": len(made)}

    first = ex_get_or_compute(r, "k", compute, 10)
    second = ex_get_or_compute(r, "k", compute, 10)
    clock.now += 11
    return first, second, ex_get_or_compute(r, "k", compute, 10)


def spending():
    r = FakeRedis()
    results = [ex_spend(r, "red", n, 100) for n in (60, 50, 40, 1)]
    return results, r.get("spent:red")


check("get_or_compute", computed, ({"n": 1}, {"n": 1}, {"n": 2}))
check("spend", spending, ([True, False, True, False], "100"))
summary()
