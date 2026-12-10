"""
Time Based Key-Value Store (LeetCode 981)
Pattern: Binary search

Build a class that remembers every value a key has had, with the time it was
set. It needs:
    set(key, value, timestamp)   save value for key at that time
    get(key, timestamp)          return the value set for key at the latest
                                 time that is <= timestamp, or "" if none

Calls to set always arrive with a larger timestamp than the set before.

Example:
    set("door", "open", 3)
    set("door", "shut", 8)
    get("door", 2)   ->  ""
    get("door", 5)   ->  "open"
    get("door", 8)   ->  "shut"

Constraints:
    1 <= len(key), len(value) <= 100, lowercase letters and digits
    1 <= timestamp <= 10_000_000
    timestamps passed to set are strictly increasing
    at most 200_000 calls in total
"""
from toolkit import check, check_fast, drive, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

class TimeMap:
    def __init__(self) -> None:
        todo()

    def set(self, key: str, value: str, timestamp: int) -> None:
        todo()

    def get(self, key: str, timestamp: int) -> str:
        todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(*calls):
        results = drive(solve, (), list(calls))
        return [r for (name, *_), r in zip(calls, results) if name == "get"]

    s = lambda k, v, t: ("set", k, v, t)
    g = lambda k, t: ("get", k, t)

    check("example: before, between and on a set time", run, ["", "open", "shut"],
          s("door", "open", 3), s("door", "shut", 8), g("door", 2), g("door", 5), g("door", 8))
    check("unknown key", run, [""], g("nothing", 5))
    check("long after the last set", run, ["b"],
          s("k", "a", 1), s("k", "b", 2), g("k", 10_000_000))
    check("keys do not share history", run, ["x", "y", ""],
          s("one", "x", 1), s("two", "y", 5), g("one", 9), g("two", 9), g("two", 4))
    check("reading between two sets of the same key", run, ["bar", "bar", "bar2", "bar2"],
          s("foo", "bar", 1), g("foo", 1), g("foo", 3), s("foo", "bar2", 4),
          g("foo", 4), g("foo", 5))
    check("a newer value that sorts before the older one", run, ["zz", "aa"],
          s("k", "zz", 10), s("k", "aa", 20), g("k", 19), g("k", 20))

    def many():
        calls = [s("log", f"v{t}", t) for t in range(1, 20_001)] + [g("log", 10_000)] * 20_000
        return drive(solve, (), calls)[20_000:] == ["v10000"] * 20_000

    check_fast("long history, many reads", many, True)


run_problem(tests, TimeMap)
