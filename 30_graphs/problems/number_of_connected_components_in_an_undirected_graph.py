"""
Number of Connected Components in an Undirected Graph (LeetCode 323)
Pattern: Graphs

There are `n` nodes numbered 0 to n - 1, and a list of undirected `edges`,
each one a pair [a, b]. A connected component is a group of nodes that can all
reach each other. Return how many components there are. A node with no edges
is a component by itself.

Examples:
    n = 5, edges = [[0, 1], [1, 2], [3, 4]]   ->  2
    n = 3, edges = []                         ->  3

Constraints:
    1 <= n <= 2_000
    0 <= len(edges) <= 5_000
    0 <= a, b < n and a != b
    no edge appears twice
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def count_components(n: int, edges: list[list[int]]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: two groups", solve, 2, 5, [[0, 1], [1, 2], [3, 4]])
    check("example: one long group", solve, 1, 5, [[0, 1], [1, 2], [2, 3], [3, 4]])
    check("no edges", solve, 3, 3, [])
    check("a single node", solve, 1, 1, [])
    check("a loop adds an edge without joining anything", solve, 2, 4, [[0, 1], [1, 2], [2, 0]])
    check("two edges into the same node", solve, 1, 3, [[0, 2], [1, 2]])
    check("two groups joined by the last edge", solve, 1, 6,
          [[0, 1], [2, 3], [4, 5], [1, 2], [3, 4]])
    check("edges written from high to low", solve, 2, 5, [[4, 3], [3, 2], [1, 0]])
    check("a chain of 2000 nodes (deep recursion breaks here)", solve, 1,
          2000, [[i, i + 1] for i in range(1999)])


run_problem(tests, count_components)
