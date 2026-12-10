"""
Contains Duplicate: worked solution

Idea: a set keeps one copy of each value. If the set is shorter than the list,
something appeared twice.

Time: O(n). Space: O(n).

Usual mistake: checking `x in some_list` for each value. A list is searched item
by item, so the whole thing becomes O(n * n). A set finds a value in one step.
"""


def contains_duplicate(nums: list[int]) -> bool:
    return len(set(nums)) < len(nums)
