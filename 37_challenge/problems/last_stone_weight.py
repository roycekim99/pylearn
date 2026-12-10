"""
Last Stone Weight (LeetCode 1046)
Pattern: Heap / priority queue

You have a pile of stones, each with a weight. In every round you take the two
heaviest stones and smash them together. If they weigh the same, both are gone.
Otherwise the lighter one is gone and the heavier one goes back in the pile with
the difference as its new weight. Return the weight of the last stone, or 0 if
none is left.

Examples:
    stones = [2, 7, 4, 1, 8, 1]  ->  1
    stones = [3]                 ->  3

Constraints:
    1 <= len(stones) <= 30
    1 <= stones[i] <= 1000
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def last_stone_weight(stones: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: several rounds", solve, 1, [2, 7, 4, 1, 8, 1])
    check("one stone", solve, 3, [3])
    check("two equal stones leave nothing", solve, 0, [9, 9])
    check("two different stones leave the difference", solve, 993, [7, 1000])
    check("the leftover goes back and is smashed again", solve, 1, [10, 4, 2, 10, 7])
    check("the new stone is often the heaviest again", solve, 1, [31, 10, 10, 10])
    check("thirty stones of the largest weight", solve, 0, [1000] * 30)
    check("odd number of equal stones", solve, 5, [5] * 29)


run_problem(tests, last_stone_weight)
