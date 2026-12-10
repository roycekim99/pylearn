"""
Climbing Stairs: worked solution

Idea: your last move was either 1 step or 2 steps, so the number of ways to
reach step n is the ways to reach n-1 plus the ways to reach n-2. You only need
to keep the last two answers while you count upward.

Time: O(n). Space: O(1).

Usual mistake: writing the recursion without a cache. It solves the same smaller
step again and again, and at n = 45 that is over a billion calls.
"""


def climb_stairs(n: int) -> int:
    before, current = 1, 1
    for _ in range(n - 1):
        before, current = current, before + current
    return current
