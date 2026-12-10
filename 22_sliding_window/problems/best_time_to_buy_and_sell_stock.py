"""
Best Time to Buy and Sell Stock (LeetCode 121)
Pattern: Sliding window

`prices[i]` is the price of one share on day i. You may buy once and sell once,
and the sale has to come on a later day than the purchase. Return the largest
profit you can make. If no trade makes money, return 0.

Examples:
    prices = [8, 3, 6, 2, 7]   ->  5     (buy at 2, sell at 7)
    prices = [9, 6, 4]         ->  0

Constraints:
    1 <= len(prices) <= 100_000
    0 <= prices[i] <= 10_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def max_profit(prices: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: buy low, sell later", solve, 5, [7, 1, 5, 3, 6, 4])
    check("example: prices only fall", solve, 0, [7, 6, 4, 3, 1])
    check("one day", solve, 0, [5])
    check("the highest price comes before the lowest", solve, 3, [9, 5, 1, 4])
    check("the best trade is before the lowest price", solve, 8, [2, 10, 1, 4])
    check("all the same price", solve, 0, [3, 3, 3])
    check("buy on the first day, sell on the last", solve, 10_000, [0, 5, 10_000])
    big = list(range(10_000, 0, -1)) * 10
    check_fast("largest input", solve, 9999, big)


run_problem(tests, max_profit)
