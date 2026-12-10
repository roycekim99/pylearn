"""
Longest Consecutive Sequence: worked solution

Idea: put the values in a set. A value starts a run only when value - 1 is
missing. From each start, count upwards while the next value is in the set.

Time: O(n). Space: O(n).

Usual mistake: counting upwards from every value. On one long run that is O(n * n).
Only count from the first value of a run.
"""


def longest_consecutive(nums: list[int]) -> int:
    values = set(nums)
    best = 0
    for n in values:
        if n - 1 not in values:
            end = n + 1
            while end in values:
                end += 1
            best = max(best, end - n)
    return best
