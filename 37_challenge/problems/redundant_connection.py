"""
Redundant Connection (LeetCode 684)
Pattern: Graphs

A tree with nodes 1 to n had one extra edge added to it, which made exactly one
cycle. You get the n edges as pairs [a, b]. Return an edge you can remove so
that the graph is a tree again. If several edges would work, return the one that
appears last in the list.

Examples:
    edges = [[1,2], [1,3], [2,3]]                 ->  [2, 3]
    edges = [[1,2], [2,3], [3,4], [1,4], [1,5]]   ->  [1, 4]

Constraints:
    3 <= n <= 1000, where n = len(edges)
    1 <= a < b <= n
    no edge is repeated and the graph is connected
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def find_redundant_connection(edges: list[list[int]]) -> list[int]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(edges):
        return list(solve([list(e) for e in edges]))

    check("example: triangle", run, [2, 3], [[1, 2], [1, 3], [2, 3]])
    check("example: cycle with a tail", run, [1, 4], [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]])
    check("the last edge in the list is not on the cycle", run, [2, 3],
          [[1, 2], [1, 3], [2, 3], [3, 4], [4, 5]])
    check("the closing edge is not the one with the biggest numbers", run, [1, 2],
          [[1, 3], [3, 4], [2, 4], [1, 2]])
    check("two groups joined late, then closed", run, [1, 4],
          [[1, 2], [3, 4], [2, 3], [1, 4]])
    check("the cycle is far from node 1", run, [4, 6],
          [[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [4, 6]])
    ring = [[i, i + 1] for i in range(1, 1000)] + [[1, 1000]]
    check("one cycle through 1000 nodes", run, [1, 1000], ring)


run_problem(tests, find_redundant_connection)
