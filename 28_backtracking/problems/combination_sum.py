"""
Combination Sum (LeetCode 39)
Pattern: Backtracking

You get a list of different positive integers `candidates` and a `target`.
Return every combination of candidates that adds up to `target`. You may use
the same candidate as many times as you like. Two combinations are the same if
they use each number the same number of times, so list each one only once. The
order of the combinations, and of the numbers inside one, does not matter.

Examples:
    candidates = [2, 3, 6, 7], target = 7  ->  [[2, 2, 3], [7]]
    candidates = [2], target = 1           ->  []

Constraints:
    1 <= len(candidates) <= 30
    2 <= candidates[i] <= 40, all different
    1 <= target <= 40
    the inputs are chosen so there are fewer than 150 combinations
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def combos(candidates, target):
        return sorted(sorted(c) for c in solve(list(candidates), target))

    check("example: two ways to make 7", combos, [[2, 2, 3], [7]], [2, 3, 6, 7], 7)
    check("example: three ways to make 8", combos,
          [[2, 2, 2, 2], [2, 3, 3], [3, 5]], [2, 3, 5], 8)
    check("target smaller than every candidate", combos, [], [2], 1)
    check("target large enough but unreachable", combos, [], [4, 6], 11)
    check("one candidate repeated many times", combos, [[2] * 20], [2], 40)
    check("candidates not in sorted order", combos, [[2, 2, 3], [7]], [7, 3, 6, 2], 7)
    check("taking the biggest first gets stuck", combos, [[3, 3, 3]], [5, 3], 9)
    check("each combination appears once", combos,
          [[2, 2, 2], [2, 4], [3, 3], [6]], [6, 4, 3, 2], 6)
    check("the target is a candidate", combos, [[40]], [40], 40)


run_problem(tests, combination_sum)
