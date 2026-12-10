"""
Two Sum: worked solution

Idea: walk the list once and remember where you saw each value in a dict. For
each number you only need to ask whether `target - number` has been seen.

Time: O(n). Space: O(n).

Usual mistake: storing the whole list in the dict before looking anything up,
which lets an element pair with itself when it is exactly half the target.
Look up first, then store.
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return [seen[target - n], i]
        seen[n] = i
    return []
