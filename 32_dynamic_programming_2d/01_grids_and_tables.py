"""
Dynamic programming: grids and tables

Tables with two indexes, for questions that depend on two things at once.
You should have done the one dimension chapter and know nested loops.
It matters in real code when you compare two sequences or plan a choice
under a limit.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Why this is worth learning
# ===========================================================================
section("1. Why this is worth learning")

# Some questions need two numbers to describe a smaller case: a row and a
# column, or an item and a budget. You keep the answers in a grid and fill it
# in an order where each cell only reads cells that are already done.

note("Decide what one cell means before you write the loops.")

# ===========================================================================
# 2. Building a grid the right way
# ===========================================================================
section("2. Building a grid the right way")

# Multiplying a list of lists copies the reference to one row, so all the
# rows are the same list.
wrong = [[0] * 3] * 2
wrong[0][0] = 7
demo("wrong")

# A comprehension makes a new row each time.
right = [[0] * 3 for _ in range(2)]
right[0][0] = 7
demo("right")

# ===========================================================================
# 3. A falling path through a triangle
# ===========================================================================
section("3. A falling path through a triangle")

# You start at the top and step down to one of the two numbers below. What is
# the largest total? Each cell asks which of its two parents is better.
triangle = [[3], [7, 4], [2, 4, 6], [8, 5, 9, 3]]
totals = [triangle[0]]
for row in triangle[1:]:
    above = totals[-1]
    totals.append([
        value + max(above[max(i - 1, 0):i + 1])
        for i, value in enumerate(row)
    ])

demo("totals")
demo("max(totals[-1])")

# ===========================================================================
# 4. An item and a budget
# ===========================================================================
section("4. An item and a budget")

# You have a 7 GB stick and some folders with a size and a score. can[i][gb]
# is the best score using the first i folders in gb gigabytes.
folders = [(3, 4), (4, 5), (2, 3)]          # (size, score)
can = [[0] * 8 for _ in range(len(folders) + 1)]
for i, (size, score) in enumerate(folders, start=1):
    for gb in range(8):
        can[i][gb] = can[i - 1][gb]                          # leave it
        if size <= gb:
            can[i][gb] = max(can[i][gb], score + can[i - 1][gb - size])  # take it

for row in can:
    print(row)
demo("can[-1][-1]")

# ===========================================================================
# 5. Looking at the neighbours
# ===========================================================================
section("5. Looking at the neighbours")

# Each row above only read the row before it. When that is true you can keep
# two rows instead of the whole grid. Pascal's triangle is the small example.
row = [1]
for _ in range(4):
    row = [a + b for a, b in zip([0] + row, row + [0])]

demo("row")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_make_grid(rows: int, cols: int, fill) -> list:
    """
    Return a rows x cols grid holding fill, where each row is its own list.
    ex_make_grid(2, 3, 0) -> [[0, 0, 0], [0, 0, 0]]
    """
    todo()


def ex_min_path_sum(grid: list) -> int:
    """
    Walk from the top left to the bottom right moving only right or down.
    Return the smallest total of the cells you step on. The grid is not empty.
    ex_min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) -> 7
    """
    todo()


def ex_largest_square(grid: list) -> int:
    """
    grid holds 0s and 1s. Return the side length of the largest square made
    only of 1s. ex_largest_square([[1, 1], [1, 1]]) -> 2
    Hint: let a cell mean the largest square ending at that cell.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------

def _rows_are_separate(rows, cols):
    grid = ex_make_grid(rows, cols, 0)
    grid[0][0] = 1
    return grid


check("grid shape", ex_make_grid, [[0, 0, 0], [0, 0, 0]], 2, 3, 0)
check("grid rows are separate", _rows_are_separate, [[1, 0], [0, 0]], 2, 2)
check("min path", ex_min_path_sum, 7, [[1, 3, 1], [1, 5, 1], [4, 2, 1]])
check("min path, one row", ex_min_path_sum, 6, [[1, 2, 3]])
check("min path, cheapest first step is a trap", ex_min_path_sum, 8,
      [[1, 1, 50], [5, 50, 50], [1, 1, 0]])
check("square 2x2", ex_largest_square, 2, [[1, 1], [1, 1]])
check("square, none", ex_largest_square, 0, [[0, 0]])
check("square inside a larger grid", ex_largest_square, 2,
      [[1, 0, 1, 1], [1, 1, 1, 1], [1, 1, 0, 1]])

summary()
