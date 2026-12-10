"""
Permutations: worked solution

Idea: build one ordering position by position. At each step try every number
that is not used yet, recurse, then take it back out.

Time: O(n * n!). Space: O(n) apart from the answer.

Usual mistake: saving `path` itself instead of a copy of it. It is emptied as
the recursion unwinds, and so is every saved entry.
"""


def permute(nums: list[int]) -> list[list[int]]:
    found: list[list[int]] = []
    path: list[int] = []

    def walk() -> None:
        if len(path) == len(nums):
            found.append(path[:])
            return
        for n in nums:
            if n not in path:
                path.append(n)
                walk()
                path.pop()

    walk()
    return found
