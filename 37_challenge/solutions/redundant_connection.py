"""
Redundant Connection: worked solution

Idea: add the edges one at a time and keep track of which nodes are already
connected (union-find). The first edge whose two ends are connected already is
the one that closes the cycle.

Time: close to O(n). Space: O(n).

Usual mistake: returning the first edge that touches two nodes you have seen.
Two seen nodes can still be in separate groups.
"""


def find_redundant_connection(edges: list[list[int]]) -> list[int]:
    parent = list(range(len(edges) + 1))

    def root(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in edges:
        ra, rb = root(a), root(b)
        if ra == rb:
            return [a, b]
        parent[ra] = rb
    return []
