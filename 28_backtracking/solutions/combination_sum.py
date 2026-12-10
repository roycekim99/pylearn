"""
Combination Sum: worked solution

Idea: build a combination one number at a time. Each step may pick the current
candidate or any later one, never an earlier one, so every combination is built
in only one order. Sorting lets you stop as soon as a candidate is too big.

Time: grows exponentially with target / smallest candidate. Space: O(target /
smallest candidate) for the path, plus the answers.

Usual mistake: restarting the loop at index 0 on each step, which gives you
[2, 2, 3] and [3, 2, 2] as two answers. The other one is appending `path`
itself instead of a copy.
"""


def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    ordered = sorted(candidates)
    found: list[list[int]] = []
    path: list[int] = []

    def extend(start: int, left: int) -> None:
        if left == 0:
            found.append(path.copy())
            return
        for i in range(start, len(ordered)):
            if ordered[i] > left:
                break
            path.append(ordered[i])
            extend(i, left - ordered[i])
            path.pop()

    extend(0, target)
    return found
