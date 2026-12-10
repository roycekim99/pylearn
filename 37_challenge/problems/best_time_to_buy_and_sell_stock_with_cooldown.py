"""
Best Time to Buy and Sell Stock with Cooldown (LeetCode 309)
Pattern: 2-D dynamic programming

`prices[i]` is the price of one share on day i. You may buy and sell as many
times as you like, holding at most one share at a time. After you sell, you must
wait one whole day before you may buy again. Return the largest total profit.

Examples:
    prices = [1, 3, 5, 0, 4]   ->  6    (buy 1, sell 3, rest, buy 0, sell 4)
    prices = [5, 4, 3]         ->  0    (never buy)

Constraints:
    1 <= len(prices) <= 5000
    0 <= prices[i] <= 1000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def max_profit(prices: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: rest between two trades", solve, 6, [1, 3, 5, 0, 4])
    check("example: falling prices", solve, 0, [5, 4, 3])
    check("one day", solve, 0, [9])
    check("two rising days", solve, 4, [1, 5])
    check("cooldown blocks buying right after a sale", solve, 3, [1, 4, 2, 4])
    check("holding longer beats selling early", solve, 5, [1, 3, 2, 6])
    check("flat prices", solve, 0, [3, 3, 3, 3])
    check("skip a small gain to take a big one", solve, 9, [1, 2, 0, 9])
    check_fast("largest input", solve, 1_667_000, [0, 1000, 0] * 1666 + [0, 1000])


run_problem(tests, max_profit)
