"""
Partition Equal Subset Sum: worked solution

Idea: an equal split means some subset adds up to half of the total. Keep the set
of sums you can reach, and extend it with one number at a time.

Time: O(n * total). Space: O(total).

Usual mistake: dealing the numbers greedily into the smaller group. It finds a split for
some lists and misses it for others.
"""


def can_partition(nums: list[int]) -> bool:
    total = sum(nums)
    if total % 2:
        return False
    half = total // 2
    sums = {0}
    for n in nums:
        sums |= {s + n for s in sums if s + n <= half}
    return half in sums
