"""
Subsets II: worked solution

Idea: sort first so equal values sit together. When you choose the next value
at one depth, skip a value equal to the one you just tried there.

Time: O(n * 2^n). Space: O(n) apart from the answer.

Usual mistake: forgetting to sort, so [2, 1, 2] produces [2, 1] and [1, 2].
"""


def subsets_with_dup(nums: list[int]) -> list[list[int]]:
    nums = sorted(nums)
    found: list[list[int]] = []
    path: list[int] = []

    def walk(start: int) -> None:
        found.append(path[:])
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            walk(i + 1)
            path.pop()

    walk(0)
    return found
