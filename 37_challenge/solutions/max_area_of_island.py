"""
Max Area of Island: worked solution

Idea: from each land cell not yet visited, walk the whole island with your own
stack, counting cells. Turn each cell into water as you take it so it is only
counted once.

Time: O(m * n). Space: O(m * n).

Usual mistake: marking a cell when you take it off the stack and counting it
again if it was pushed twice. Mark it when you push it. A recursive walk can
also pass Python's recursion limit on a 50 by 50 island.
"""


def max_area_of_island(grid: list[list[int]]) -> int:
    rows, cols = len(grid), len(grid[0])
    best = 0
    for r in range(rows):
        for c in range(cols):
            if not grid[r][c]:
                continue
            grid[r][c] = 0
            stack, area = [(r, c)], 0
            while stack:
                y, x = stack.pop()
                area += 1
                for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if 0 <= ny < rows and 0 <= nx < cols and grid[ny][nx]:
                        grid[ny][nx] = 0
                        stack.append((ny, nx))
            best = max(best, area)
    return best
