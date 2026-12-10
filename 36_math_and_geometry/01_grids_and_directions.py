"""
Grids: indexes, directions and in-place changes

Moving around a list of lists by row and column.
You should know lists, slicing and nested loops.
It matters in real code for images, spreadsheets, maps and game boards.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Why this is worth learning
# ===========================================================================
section("1. Why this is worth learning")

# An image is a grid of pixels and a spreadsheet is a grid of cells. Most
# mistakes with grids come from mixing up rows and columns, or from changing a
# cell that you still need to read.

note("grid[row][col]: the row comes first and counts downward.")

# ===========================================================================
# 2. Rows, columns and size
# ===========================================================================
section("2. Rows, columns and size")

grid = [[1, 2, 3],
        [4, 5, 6]]

demo("len(grid), len(grid[0])")      # rows, columns
demo("grid[1]")                      # one row
demo("[row[1] for row in grid]")     # one column
demo("list(zip(*grid))")             # every column, as tuples

# ===========================================================================
# 3. Numbering the cells
# ===========================================================================
section("3. Numbering the cells")

# divmod turns a running number into a row and a column.
demo("divmod(4, 3)")                 # cell 4 in a grid 3 wide
demo("1 * 3 + 1")                    # and back again

# ===========================================================================
# 4. Changing the grid you were given
# ===========================================================================
section("4. Changing the grid you were given")

# Assigning to the name makes a local list. Assigning into the list changes
# what the caller sees.
def rebind(items):
    items = items[::-1]

def in_place(items):
    items[:] = items[::-1]

letters = ["a", "b", "c"]
rebind(letters)
demo("letters")
in_place(letters)
demo("letters")

# ===========================================================================
# 5. Directions
# ===========================================================================
section("5. Directions")

# A direction is a change in row and a change in column. Check the bounds
# before you read, because a negative index wraps around without an error.
STEPS = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}
r, c = 0, 0
for name, (dr, dc) in STEPS.items():
    nr, nc = r + dr, c + dc
    inside = 0 <= nr < len(grid) and 0 <= nc < len(grid[0])
    print(f"  {name:<5} -> ({nr}, {nc}) inside: {inside}")

demo("grid[-1][0]")                  # wraps to the last row

# ===========================================================================
# 6. Swapping without a spare variable
# ===========================================================================
section("6. Swapping without a spare variable")

pair = [[1, 2], [3, 4]]
pair[0][0], pair[1][1] = pair[1][1], pair[0][0]
demo("pair")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_mirror(image: list) -> None:
    """
    Flip the image left to right, changing the list you were given.
    [[1, 2], [3, 4]] becomes [[2, 1], [4, 3]].
    """
    todo()


def ex_neighbours(grid: list, row: int, col: int) -> list:
    """
    Return the values above, below, left and right of (row, col), in that
    order, leaving out positions outside the grid.
    ex_neighbours([[1, 2], [3, 4]], 0, 0) -> [3, 2]
    """
    todo()


def ex_diagonal_sum(square: list) -> int:
    """
    Add the cells on both diagonals of a square grid, counting the centre once.
    ex_diagonal_sum([[1, 2], [3, 4]]) -> 10
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------

def _mirrored(image):
    ex_mirror(image)
    return image


check("mirror", _mirrored, [[2, 1], [4, 3]], [[1, 2], [3, 4]])
check("mirror odd width", _mirrored, [[3, 2, 1]], [[1, 2, 3]])
check("neighbours in a corner", ex_neighbours, [3, 2], [[1, 2], [3, 4]], 0, 0)
check("neighbours in the middle", ex_neighbours, [2, 8, 4, 6],
      [[1, 2, 3], [4, 5, 6], [7, 8, 9]], 1, 1)
check("neighbours of a single cell", ex_neighbours, [], [[5]], 0, 0)
check("diagonals, even size", ex_diagonal_sum, 10, [[1, 2], [3, 4]])
check("diagonals, odd size", ex_diagonal_sum, 25, [[1, 2, 3], [4, 5, 6], [7, 8, 9]])

summary()
