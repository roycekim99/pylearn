"""
Trapping Rain Water (LeetCode 42)
Pattern: Two pointers

You get a list `height` of non-negative integers. Each number is the height of
a bar of width 1, and the bars stand side by side. After rain, water stays in
the dips between bars. Return how many units of water are held in total.

Examples:
    height = [3, 0, 2]            ->  2
    height = [4, 1, 0, 2, 3]      ->  6

Constraints:
    1 <= len(height) <= 20_000
    0 <= height[i] <= 100_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def trap(height: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(height):
        return solve(height)

    check("example: one dip", run, 2, [3, 0, 2])
    check("example: wider dip", run, 6, [4, 1, 0, 2, 3])
    check("several dips of different depth", run, 6, [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1])
    check("one bar", run, 0, [7])
    check("two bars", run, 0, [5, 5])
    check("only rising, so nothing is held", run, 0, [1, 2, 3, 4])
    check("only falling, so nothing is held", run, 0, [4, 3, 2, 1])
    check("tallest bar in the middle", run, 3, [2, 0, 5, 0, 1])
    check("flat floor at zero", run, 0, [0, 0, 0])
    check("equal peaks around a plateau", run, 3, [3, 2, 2, 2, 3])
    big = [100_000] + [0] * 19_998 + [100_000]
    check_fast("largest input, one huge basin", run, 1_999_800_000, big)


run_problem(tests, trap)
