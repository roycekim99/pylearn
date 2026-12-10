"""
Coin Change (LeetCode 322)
Pattern: 1-D dynamic programming

You have coin values in the list `coins`, and as many of each coin as you want.
Return the smallest number of coins that adds up to exactly `amount`. Return -1
if no combination of coins makes that amount.

Examples:
    coins = [1, 2, 5], amount = 11   ->  3     (5 + 5 + 1)
    coins = [2], amount = 3          ->  -1

Constraints:
    1 <= len(coins) <= 12
    1 <= coins[i] <= 2**31 - 1
    0 <= amount <= 10_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def coin_change(coins: list[int], amount: int) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: three coins", solve, 3, [1, 2, 5], 11)
    check("example: impossible", solve, -1, [2], 3)
    check("amount zero needs no coins", solve, 0, [1], 0)
    check("taking the largest coin first is not optimal", solve, 2, [1, 3, 4], 6)
    check("taking the largest coin first gets stuck", solve, 3, [5, 3], 9)
    check("a coin far larger than the amount", solve, -1, [2147483647], 2)
    check("coins in no particular order", solve, 4, [2, 5, 10, 1], 27)
    check("awkward coin values", solve, 20, [186, 419, 83, 408], 6249)
    check_fast("largest amount", solve, 2000, [1, 2, 5], 10_000)


run_problem(tests, coin_change)
