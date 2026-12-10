# Solutions: 36_math_and_geometry

Try for 15 minutes before you read these.

## 01_grids_and_directions.py

```python
def ex_mirror(image: list) -> None:
    for row in image:
        row.reverse()

def ex_neighbours(grid: list, row: int, col: int) -> list:
    out = []
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        r, c = row + dr, col + dc
        if 0 <= r < len(grid) and 0 <= c < len(grid[0]):
            out.append(grid[r][c])
    return out

def ex_diagonal_sum(square: list) -> int:
    n = len(square)
    return sum(square[r][c] for r in range(n) for c in range(n)
               if r == c or r + c == n - 1)
```
