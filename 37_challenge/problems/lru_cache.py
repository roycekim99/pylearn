"""
LRU Cache (LeetCode 146)
Pattern: Linked list

Build a cache that holds at most `capacity` keys. It needs:
    get(key)          return the value, or -1 if the key is not there
    put(key, value)   add or update the key
When a put would go over capacity, remove the key that was used least recently.
A get or a put on a key counts as using it. Both methods should take constant
time on average.

Example with capacity 2:
    put(1, 10), put(2, 20)
    get(1)       ->  10
    put(3, 30)       key 2 is removed
    get(2)       ->  -1

Constraints:
    1 <= capacity <= 3000
    0 <= key <= 10_000
    0 <= value <= 100_000
    at most 200_000 calls in total
"""
from toolkit import check, check_fast, drive, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

class LRUCache:
    def __init__(self, capacity: int) -> None:
        todo()

    def get(self, key: int) -> int:
        todo()

    def put(self, key: int, value: int) -> None:
        todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(capacity, *calls):
        results = drive(solve, (capacity,), list(calls))
        return [r for (name, *_), r in zip(calls, results) if name == "get"]

    p = lambda k, v: ("put", k, v)
    g = lambda k: ("get", k)

    check("example: the least recently used key leaves", run, [10, -1, 30],
          2, p(1, 10), p(2, 20), g(1), p(3, 30), g(2), g(3))
    check("missing key", run, [-1], 1, g(0))
    check("capacity 1", run, [-1, 6], 1, p(1, 5), p(2, 6), g(1), g(2))
    check("updating a key does not evict anything", run, [11, 20],
          2, p(1, 10), p(2, 20), p(1, 11), g(1), g(2))
    check("updating a key counts as using it", run, [11, -1, 30],
          2, p(1, 10), p(2, 20), p(1, 11), p(3, 30), g(1), g(2), g(3))
    check("a get of a missing key changes nothing", run, [-1, -1, -1, 20, 30],
          2, p(1, 10), p(2, 20), g(9), p(3, 30), g(9), g(1), g(2), g(3))
    check("zero is a valid key and value", run, [0], 1, p(0, 0), g(0))

    def busy():
        fill = [p(k, k) for k in range(3000)]
        reads = [g(2999)] * 60_000
        churn = [p(k, k) for k in range(3000, 10_001)] * 2
        results = drive(solve, (3000,), fill + reads + churn + [g(10_000), g(0)])
        return results[3000:63_000] == [2999] * 60_000 and results[-2:] == [10_000, -1]

    check_fast("full cache with many calls", busy, True)


run_problem(tests, LRUCache)
