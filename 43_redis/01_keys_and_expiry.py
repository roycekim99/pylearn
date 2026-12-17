"""
keys and expiry: set, get, incr and time to live

Redis is a very large dict that lives in its own process, so many programs can
share it. You should know dicts (Chapter 03). The feature a dict lacks is that
a key can delete itself after a number of seconds.
"""

from fake_redis import Clock, FakeRedis
from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. set and get
# ===========================================================================
section("1. set and get")

clock = Clock()
r = FakeRedis(clock)
r.set("user:1:name", "Ada")              # colons group keys, by habit
demo("r.get('user:1:name')")
demo("r.get('user:2:name')")             # a missing key is None
r.set("visits", 10)
demo("r.get('visits')")                  # values come back as strings

# ===========================================================================
# 2. Counting
# ===========================================================================
section("2. Counting")

# INCR reads, adds one and writes as a single step, so two programs counting
# at the same moment cannot lose an update. get + set can.
demo("r.incr('visits')")
demo("r.incr('brand_new')")              # a missing key starts at 0

# ===========================================================================
# 3. Expiry
# ===========================================================================
section("3. Expiry")

r.set("session:abc", "ada", ex=30)       # gone after 30 seconds
demo("r.ttl('session:abc')")
clock.now += 31                          # pretend half a minute passed
demo("r.get('session:abc')")
demo("r.ttl('session:abc')")             # -2: no such key
note("nx=True means 'only if the key is not there yet', which makes a simple lock.")
demo("r.set('lock', 'me', nx=True, ex=10)")
demo("r.set('lock', 'you', nx=True, ex=10)")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit. `r` is a Redis client.

def ex_key(kind: str, ident) -> str:
    """ex_key("user", 7) -> 'user:7'"""
    todo()


def ex_count_view(r, page: str) -> int:
    """Add one to the key views:<page> and return the new number."""
    todo()


def ex_take_lock(r, name: str, owner: str, seconds: int) -> bool:
    """
    Set lock:<name> to owner for `seconds`, only if nobody holds it. Return
    True when you got it.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------


def views():
    r = FakeRedis()
    return ex_count_view(r, "home"), ex_count_view(r, "home"), r.get("views:home")


def locks():
    clock = Clock()
    r = FakeRedis(clock)
    first = ex_take_lock(r, "job", "a", 5)
    second = ex_take_lock(r, "job", "b", 5)
    clock.now += 6
    return first, second, ex_take_lock(r, "job", "b", 5), r.get("lock:job")


check("key", ex_key, "user:7", "user", 7)
check("count_view", views, (1, 2, "2"))
check("take_lock", locks, (True, False, True, "b"))
summary()
