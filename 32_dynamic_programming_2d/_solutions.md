# Solutions: 32_dynamic_programming_2d

Try for 15 minutes before you read these.

## 01_grids_and_tables.py

```python
def ex_make_grid(rows: int, cols: int, fill) -> list:
    return [[fill] * cols for _ in range(rows)]

def ex_min_path_sum(grid: list) -> int:
    best = [float("inf")] * len(grid[0])
    best[0] = 0
    for row in grid:
        for c, value in enumerate(row):
            left = best[c - 1] if c else float("inf")
            best[c] = value + min(best[c], left)
    return best[-1]

def ex_largest_square(grid: list) -> int:
    side = [[0] * len(row) for row in grid]
    best = 0
    for r, row in enumerate(grid):
        for c, value in enumerate(row):
            if value:
                if r and c:
                    side[r][c] = 1 + min(side[r - 1][c], side[r][c - 1], side[r - 1][c - 1])
                else:
                    side[r][c] = 1
                best = max(best, side[r][c])
    return best
```
