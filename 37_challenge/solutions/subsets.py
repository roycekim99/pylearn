"""
Subsets: worked solution

Idea: start with only the empty subset. For each number, copy every subset you
already have and add the number to the copy.

Time: O(n * 2^n). Space: O(n * 2^n) for the answer.

Usual mistake: with recursion, appending the working list itself instead of a
copy, so every entry in the answer ends up as the same list.
"""


def subsets(nums: list[int]) -> list[list[int]]:
    found: list[list[int]] = [[]]
    for n in nums:
        found += [s + [n] for s in found]
    return found
