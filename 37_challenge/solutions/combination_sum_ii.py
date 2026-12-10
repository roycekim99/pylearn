"""
Combination Sum II: worked solution

Idea: sort the candidates. At each depth pick the next one from a later
position, skip a value you already tried at this depth, and stop as soon as a
value is larger than what is left.

Time: O(n * 2^n) in the worst case, far less with the cuts. Space: O(target).

Usual mistake: collecting every answer in a set to remove repeats. The search
still walks all of them and never finishes on long runs of equal values.
"""


def combination_sum2(candidates: list[int], target: int) -> list[list[int]]:
    nums = sorted(candidates)
    found: list[list[int]] = []
    path: list[int] = []

    def walk(start: int, left: int) -> None:
        if left == 0:
            found.append(path[:])
            return
        for i in range(start, len(nums)):
            if nums[i] > left:
                break
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            walk(i + 1, left - nums[i])
            path.pop()

    walk(0, target)
    return found
