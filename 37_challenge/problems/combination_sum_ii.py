"""
Combination Sum II (LeetCode 40)
Pattern: Backtracking

You get a list of positive integers `candidates` and a `target`. Return every
different combination of them that adds up to `target`. Each position in the
list can be used at most once. Equal values at different positions may both be
used, but the same combination of values must be listed only once. Any order is
accepted.

Examples:
    candidates = [10,1,2,7,6,1,5], target = 8  ->  [[1,1,6], [1,2,5], [1,7], [2,6]]
    candidates = [2,5,2,1,2], target = 5       ->  [[1,2,2], [5]]

Constraints:
    1 <= len(candidates) <= 100
    1 <= candidates[i] <= 50
    1 <= target <= 30
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def combination_sum2(candidates: list[int], target: int) -> list[list[int]]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(candidates, target):
        return sorted(sorted(c) for c in solve(list(candidates), target))

    check("example: repeated ones", run, [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]],
          [10, 1, 2, 7, 6, 1, 5], 8)
    check("example: three twos", run, [[1, 2, 2], [5]], [2, 5, 2, 1, 2], 5)
    check("no combination works", run, [], [3, 5, 7], 4)
    check("one element equal to the target", run, [[1]], [1], 1)
    check("one element cannot be used twice", run, [], [4], 8)
    check("every value is larger than the target", run, [], [40, 50], 30)
    check("equal values used together", run, [[3, 3]], [3, 3, 3], 6)
    check_fast("100 ones", run, [[1] * 30], [1] * 100, 30)


run_problem(tests, combination_sum2)
