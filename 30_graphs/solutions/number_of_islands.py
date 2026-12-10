"""
Number of Islands: worked solution

Idea: scan the grid. Each time you meet land you have not visited, count one
island and flood outwards from it, marking every connected land cell. A list
used as a stack replaces recursion, because a big island is deeper than
Python's recursion limit.

Time: O(rows * cols). Space: O(rows * cols).

Usual mistake: only looking right and down while flooding, which splits shapes
that bend back up or left.
"""


def num_islands(grid: list[list[str]]) -> int:
    rows, cols = len(grid), len(grid[0])
    seen: set[tuple[int, int]] = set()
    islands = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "1" or (r, c) in seen:
                continue
            islands += 1
            seen.add((r, c))
            stack = [(r, c)]
            while stack:
                y, x = stack.pop()
                for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if 0 <= ny < rows and 0 <= nx < cols and grid[ny][nx] == "1" \
                            and (ny, nx) not in seen:
                        seen.add((ny, nx))
                        stack.append((ny, nx))
    return islands
