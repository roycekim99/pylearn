"""
Gas Station (LeetCode 134)
Pattern: Greedy

Gas stations stand on a circular road. Station i gives you `gas[i]` units of
fuel, and driving from station i to the next one uses `cost[i]` units. Your tank
starts empty and has no size limit. Return the index of the station where you can
start and drive one full lap in the forward direction. Return -1 if no station
works. When a start exists, there is only one.

Examples:
    gas = [1, 5, 2], cost = [3, 2, 2]   ->  1
    gas = [2, 2], cost = [3, 2]         ->  -1

Constraints:
    1 <= len(gas) == len(cost) <= 100_000
    0 <= gas[i], cost[i] <= 10_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def can_complete_circuit(gas: list[int], cost: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: start in the middle", solve, 1, [1, 5, 2], [3, 2, 2])
    check("example: not enough fuel", solve, -1, [2, 2], [3, 2])
    check("one station that works", solve, 0, [4], [4])
    check("one station that fails", solve, -1, [3], [4])
    check("start at the last station", solve, 2, [0, 0, 6], [2, 2, 1])
    check("biggest single surplus is not the start", solve, 2, [5, 0, 4, 0], [1, 5, 1, 2])
    n = 100_000
    check_fast("100 000 stations", solve, n - 1,
               [1] * (n - 1) + [2], [1] * (n - 2) + [2, 1])


run_problem(tests, can_complete_circuit)
