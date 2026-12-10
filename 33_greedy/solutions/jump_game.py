"""
Jump Game: worked solution

Idea: walk forward and keep the farthest position you can reach so far. If
you arrive at a position beyond it, there is a gap you cannot cross.

Time: O(n). Space: O(1).

Usual mistake: always jumping as far as you can. A shorter jump may land on a much
bigger number.
"""


def can_jump(nums: list[int]) -> bool:
    reach = 0
    for i, jump in enumerate(nums):
        if i > reach:
            return False
        reach = max(reach, i + jump)
    return True
