"""
House Robber: worked solution

Idea: at each house you choose between skipping it (keep the best total so
far) and taking it (its money plus the best total from two houses back). Keep
those two totals as you walk along the row.

Time: O(n). Space: O(1).

Usual mistake: comparing only the even positions against the odd positions. The
best choice sometimes leaves two houses in a row untouched.
"""


def rob(nums: list[int]) -> int:
    two_back, best = 0, 0
    for money in nums:
        two_back, best = best, max(best, two_back + money)
    return best
