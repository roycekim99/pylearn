"""
Detect Squares (LeetCode 2013)
Pattern: Math and geometry

Design a class that collects points on a grid and counts squares.

`add(point)` stores a point `[x, y]`. The same point may be added several times,
and every copy counts.

`count(point)` returns the number of ways to pick three stored points that form,
together with the query point, a square with sides parallel to the axes and an
area above zero. The query point is not stored by this call.

Example:
    add([0, 0]), add([0, 2]), add([2, 0])
    count([2, 2])   ->  1
    add([2, 0])
    count([2, 2])   ->  2

Constraints:
    every point is [x, y] with 0 <= x, y <= 1000
    at most 3000 calls to add and count in total
"""
from toolkit import check, check_fast, drive, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

class DetectSquares:
    def __init__(self):
        todo()

    def add(self, point: list[int]) -> None:
        todo()

    def count(self, point: list[int]) -> int:
        todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def counts(added, queries):
        calls = [("add", p) for p in added] + [("count", q) for q in queries]
        return drive(solve, (), calls)[len(added):]

    corner = [[0, 0], [0, 2], [2, 0]]
    check("example: one square", counts, [1], corner, [[2, 2]])
    check("example: a duplicate point counts again", counts, [2], [*corner, [2, 0]], [[2, 2]])
    check("nothing stored", counts, [0], [], [[5, 5]])
    check("rectangle is not a square", counts, [0], [[0, 0], [0, 2], [3, 0]], [[3, 2]])
    check("tilted square does not count", counts, [0], [[1, 0], [0, 1], [2, 1]], [[1, 2]])
    check("zero area does not count", counts, [0], [[4, 4], [4, 4], [4, 4]], [[4, 4]])
    check("squares on both sides of the query", counts, [4],
          [[x, y] for x in range(3) for y in range(3) if (x, y) != (1, 1)], [[1, 1]])
    check("count does not store the query point", counts, [1, 1], corner, [[2, 2], [2, 2]])
    check("duplicates multiply", counts, [8], corner * 2, [[2, 2]])
    check("largest coordinates", counts, [1], [[0, 0], [0, 1000], [1000, 0]], [[1000, 1000]])
    grid = [[x, y] for x in range(50) for y in range(40)]
    check_fast("2000 points, then 400 counts", counts, [78] * 400, grid, [[25, 20]] * 400)


run_problem(tests, DetectSquares)
