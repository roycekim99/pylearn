"""
Min Cost to Connect All Points (LeetCode 1584)
Pattern: Advanced graphs

You get points [x, y] on a grid. Linking two points costs the Manhattan distance
between them, |x1 - x2| + |y1 - y2|. Return the smallest total cost of links
such that you can get from any point to any other through them.

Examples:
    points = [[0,0], [1,1], [3,0]]    ->  5
    points = [[4,4]]                  ->  0

Constraints:
    1 <= len(points) <= 1000
    -1_000_000 <= x, y <= 1_000_000
    all points are different
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def min_cost_connect_points(points: list[list[int]]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(points):
        return solve([list(p) for p in points])

    check("example: three points", run, 5, [[0, 0], [1, 1], [3, 0]])
    check("one point costs nothing", run, 0, [[4, 4]])
    check("two points at opposite corners", run, 4_000_000,
          [[-1000000, -1000000], [1000000, 1000000]])
    check("five points", run, 20, [[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]])
    check("a chain in input order is not cheapest", run, 10, [[0, 0], [10, 0], [1, 0], [9, 0]])
    check("a star from the first point is not cheapest", run, 6,
          [[0, 0], [2, 0], [4, 0], [6, 0]])
    check("two close pairs far apart", run, 101, [[0, 0], [0, 1], [99, 0], [99, 1]])
    check("300 points on a line, shuffled", run, 299, [[(i * 7) % 300, 0] for i in range(300)])


run_problem(tests, min_cost_connect_points)
