"""
Graph Valid Tree (LeetCode 261)
Pattern: Graphs

There are `n` nodes numbered 0 to n - 1, and a list of undirected `edges`.
Return True if together they form a tree: every node can reach every other
node, and there is no loop.

Examples:
    n = 5, edges = [[0, 1], [0, 2], [0, 3], [1, 4]]           ->  True
    n = 5, edges = [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]   ->  False

Constraints:
    1 <= n <= 2_000
    0 <= len(edges) <= 5_000
    0 <= a, b < n and a != b
    no edge appears twice
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def valid_tree(n: int, edges: list[list[int]]) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    check("example: a tree", solve, True, 5, [[0, 1], [0, 2], [0, 3], [1, 4]])
    check("example: has a loop", solve, False, 5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]])
    check("a single node", solve, True, 1, [])
    check("two nodes with no edge", solve, False, 2, [])
    check("two separate pieces, no loop", solve, False, 4, [[0, 1], [2, 3]])
    check("n - 1 edges, but a loop and a lonely node", solve, False,
          4, [[0, 1], [1, 2], [2, 0]])
    check("edges written child first", solve, True, 4, [[1, 0], [2, 0], [3, 2]])
    check("two edges into the same node", solve, True, 3, [[0, 2], [1, 2]])
    check("a chain of 2000 nodes (deep recursion breaks here)", solve, True,
          2000, [[i, i + 1] for i in range(1999)])


run_problem(tests, valid_tree)
