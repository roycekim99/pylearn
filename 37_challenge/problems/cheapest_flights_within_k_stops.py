"""
Cheapest Flights Within K Stops (LeetCode 787)
Pattern: Advanced graphs

There are `n` cities numbered from 0 and a list of one-way flights
[from, to, price]. Return the lowest total price to get from `src` to `dst`
with at most `k` stops in between, so at most k + 1 flights. Return -1 if you
cannot.

Examples:
    flights = [[0,1,100], [1,2,100], [0,2,500]], n = 3, src = 0, dst = 2
        k = 1  ->  200
        k = 0  ->  500

Constraints:
    1 <= n <= 100
    0 <= len(flights) <= n * (n - 1) / 2
    1 <= price <= 10_000, at most one flight from one city to another
    0 <= src, dst, k < n, src != dst
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def find_cheapest_price(n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(n, flights, src, dst, k):
        return solve(n, [list(f) for f in flights], src, dst, k)

    tri = [[0, 1, 100], [1, 2, 100], [0, 2, 500]]
    check("example: one stop allowed", run, 200, 3, tri, 0, 2, 1)
    check("example: no stops allowed", run, 500, 3, tri, 0, 2, 0)
    check("no flights at all", run, -1, 2, [], 0, 1, 1)
    check("too many stops needed", run, -1, 4, [[0, 1, 1], [1, 2, 1], [2, 3, 1]], 0, 3, 1)
    check("flights are one way", run, -1, 2, [[1, 0, 5]], 0, 1, 1)
    check("flights listed in route order still count one at a time", run, -1, 4,
          [[0, 1, 1], [1, 2, 1], [2, 3, 1]], 0, 3, 0)
    check("the cheapest way to a middle city uses too many stops", run, 7, 4,
          [[0, 1, 1], [1, 2, 1], [0, 2, 5], [2, 3, 2]], 0, 3, 1)
    dense = [[i, j, (j - i) ** 2] for i in range(40) for j in range(39, i, -1)]
    check_fast("40 cities with many routes", run, 39, 40, dense, 0, 39, 39)


run_problem(tests, find_cheapest_price)
