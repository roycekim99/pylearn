"""
Search a 2D Matrix: worked solution

Idea: read the rows one after another and you have one sorted list of
rows * cols numbers. Binary search over positions 0 to rows * cols - 1, and
turn a position into a cell with divmod(position, cols).

Time: O(log(rows * cols)). Space: O(1).

Usual mistake: dividing by the number of rows when you need the number of
columns. Square test grids hide this.
"""


def search_matrix(matrix: list[list[int]], target: int) -> bool:
    cols = len(matrix[0])
    low, high = 0, len(matrix) * cols - 1
    while low <= high:
        mid = (low + high) // 2
        row, col = divmod(mid, cols)
        value = matrix[row][col]
        if value == target:
            return True
        if value < target:
            low = mid + 1
        else:
            high = mid - 1
    return False
