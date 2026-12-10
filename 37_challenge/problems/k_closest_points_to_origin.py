"""
K Closest Points to Origin (LeetCode 973)
Pattern: Heap / priority queue

You get a list of points [x, y] on a flat plane and a number `k`. Return the
`k` points nearest to (0, 0), using straight-line distance. You can return them
in any order. The set of points that belongs in the answer is always unique.

Examples:
    points = [[1, 3], [-2, 2]], k = 1           ->  [[-2, 2]]
    points = [[3, 3], [5, -1], [-2, 4]], k = 2  ->  [[3, 3], [-2, 4]]

Constraints:
    1 <= k <= len(points) <= 10_000
    -10_000 <= x, y <= 10_000
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def k_closest(points: list[list[int]], k: int) -> list[list[int]]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def closest(points, k):
        return sorted(list(p) for p in solve([list(p) for p in points], k))

    check("example: one of two", closest, [[-2, 2]], [[1, 3], [-2, 2]], 1)
    check("example: two of three", closest, [[-2, 4], [3, 3]], [[3, 3], [5, -1], [-2, 4]], 2)
    check("k equals the number of points", closest, [[0, 1], [1, 0]], [[1, 0], [0, 1]], 2)
    check("the origin itself", closest, [[0, 0]], [[1, 1], [0, 0], [2, 2]], 1)
    check("large negative coordinates are far away", closest, [[1, 1]],
          [[-10000, -10000], [1, 1]], 1)
    check("sum of absolute values gives the wrong order", closest, [[3, 3]],
          [[0, 5], [3, 3]], 1)
    check("x + y gives the wrong order", closest, [[1, 1]], [[-5, -5], [1, 1]], 1)
    check("the same point twice", closest, [[1, 2], [1, 2]], [[1, 2], [9, 9], [1, 2]], 2)
    many = [[i, -i] for i in range(10_000, 0, -1)]
    check("10,000 points listed farthest first", closest, [[1, -1], [2, -2], [3, -3]], many, 3)


run_problem(tests, k_closest)
