"""
Coin Change II (LeetCode 518)
Pattern: 2-D dynamic programming

You get a target `amount` and a list of different coin values. You have as many
coins of each value as you want. Return how many different combinations of coins
add up to `amount`. Order does not matter: 1+2 and 2+1 are one combination.
There is one way to make 0 (use no coins). The answer fits in a signed 32-bit
integer.

Examples:
    amount = 4, coins = [1, 2, 3]   ->  4    (1111, 112, 22, 13)
    amount = 7, coins = [2, 4]      ->  0

Constraints:
    1 <= len(coins) <= 300
    1 <= coins[i] <= 5000, all values different
    0 <= amount <= 5000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def change(amount: int, coins: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: four combinations", solve, 4, 4, [1, 2, 3])
    check("example: impossible", solve, 0, 7, [2, 4])
    check("amount zero", solve, 1, 0, [5])
    check("one coin equal to the amount", solve, 1, 10, [10])
    check("coin larger than the amount", solve, 0, 3, [5])
    check("order must not be counted twice", solve, 3, 5, [2, 1])
    check("unsorted coins", solve, 4, 5, [5, 1, 2])
    check_fast("large amount with many combinations", solve, 321335886, 1000,
               [1, 2, 5, 10, 20, 50, 100, 200])


run_problem(tests, change)
