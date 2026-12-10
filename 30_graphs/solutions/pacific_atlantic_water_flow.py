"""
Pacific Atlantic Water Flow: worked solution

Idea: work backwards. Start from every cell on an ocean's edges and climb to
neighbours that are the same height or higher. The cells you reach can drain
into that ocean. Do this once per ocean and keep the cells in both sets.

Time: O(rows * cols). Space: O(rows * cols).

Usual mistake: assuming water only moves towards the ocean's direction. A path
to the Pacific can go down or right for a while.
"""


def pacific_atlantic(heights: list[list[int]]) -> list[list[int]]:
    rows, cols = len(heights), len(heights[0])

    def climb(start: list[tuple[int, int]]) -> set[tuple[int, int]]:
        seen = set(start)
        stack = list(seen)
        while stack:
            r, c = stack.pop()
            for y, x in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= y < rows and 0 <= x < cols and (y, x) not in seen \
                        and heights[y][x] >= heights[r][c]:
                    seen.add((y, x))
                    stack.append((y, x))
        return seen

    pacific = climb([(0, c) for c in range(cols)] + [(r, 0) for r in range(rows)])
    atlantic = climb([(rows - 1, c) for c in range(cols)] + [(r, cols - 1) for r in range(rows)])
    return [[r, c] for r, c in pacific & atlantic]
