"""
Hand of Straights (LeetCode 846)
Pattern: Greedy

You hold a hand of numbered cards. Decide whether you can arrange all of them
into groups of exactly `group_size` cards, where the values in each group are
consecutive. Return True or False.

Examples:
    hand = [5, 1, 3, 2, 4, 6], group_size = 3   ->  True    (123 and 456)
    hand = [1, 2, 4, 5], group_size = 4         ->  False

Constraints:
    1 <= len(hand) <= 10_000
    0 <= hand[i] <= 1_000_000_000
    1 <= group_size <= len(hand)
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def is_n_straight_hand(hand: list[int], group_size: int) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: two runs", solve, True, [5, 1, 3, 2, 4, 6], 3)
    check("example: gap in the middle", solve, False, [1, 2, 4, 5], 4)
    check("groups of one", solve, True, [8, 8, 2], 1)
    check("length does not divide", solve, False, [1, 2, 3, 4], 3)
    check("overlapping runs with repeats", solve, True, [1, 2, 2, 3, 3, 4], 3)
    check("too many copies of one card", solve, False, [1, 1, 2, 2, 2, 3], 3)
    check("equal cards are not consecutive", solve, False, [4, 4], 2)
    check_fast("far apart values", solve, True, [10**9, 0, 1, 10**9 - 1], 2)


run_problem(tests, is_n_straight_hand)
