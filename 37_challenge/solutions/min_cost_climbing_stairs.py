"""
Min Cost Climbing Stairs: worked solution

Idea: the cheapest way to arrive at a position is the better of two options: come
from one step back or from two steps back, and pay that step's price. You only
need the last two answers.

Time: O(n). Space: O(1).

Usual mistake: returning the cost of standing on the last step. The top is one past it, and
you may reach the top from either of the last two steps.
"""


def min_cost_climbing_stairs(cost: list[int]) -> int:
    two_back = one_back = 0
    for i in range(2, len(cost) + 1):
        two_back, one_back = one_back, min(one_back + cost[i - 1], two_back + cost[i - 2])
    return one_back
