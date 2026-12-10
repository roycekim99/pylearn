"""
Koko Eating Bananas (LeetCode 875)
Pattern: Binary search

Koko has several piles of bananas, listed in `piles`, and `h` hours before the
guards come back. She picks one whole-number speed k. Each hour she chooses one
pile and eats up to k bananas from it. If the pile has fewer than k left, she
finishes it and waits for the next hour. Return the smallest k that lets her
eat every banana within h hours.

Examples:
    piles = [4, 9], h = 5          ->  3
    piles = [4, 9], h = 2          ->  9

Constraints:
    1 <= len(piles) <= 10_000
    len(piles) <= h <= 1_000_000_000
    1 <= piles[i] <= 1_000_000_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def min_eating_speed(piles: list[int], h: int) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(piles, h):
        return solve(piles, h)

    check("example: some spare hours", run, 3, [4, 9], 5)
    check("example: one hour per pile", run, 9, [4, 9], 2)
    check("the usual four piles", run, 4, [3, 6, 7, 11], 8)
    check("unsorted piles", run, 23, [30, 11, 23, 4, 20], 6)
    check("one pile, rounding up", run, 4, [10], 3)
    check("more hours than bananas gives speed 1", run, 1, [2, 3], 1_000_000_000)
    check("one banana", run, 1, [1], 1)
    check("leftover time in an hour cannot move to another pile", run, 2, [1, 1, 1, 2], 4)
    check_fast("huge piles and few hours", run, 1_000_000_000,
               [1_000_000_000] * 10_000, 10_000)


run_problem(tests, min_eating_speed)
