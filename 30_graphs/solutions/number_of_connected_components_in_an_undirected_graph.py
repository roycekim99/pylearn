"""
Number of Connected Components in an Undirected Graph: worked solution

Idea: union-find. Every node starts as its own group. Each edge that joins two
different groups merges them and lowers the count by one.

Time: close to O(n + edges). Space: O(n).

Usual mistake: linking the two nodes of the edge directly. You have to find the
root of each group first and link the roots.
"""


def count_components(n: int, edges: list[list[int]]) -> int:
    parent = list(range(n))

    def root(node: int) -> int:
        while parent[node] != node:
            parent[node] = parent[parent[node]]   # shorten the path as you go
            node = parent[node]
        return node

    groups = n
    for a, b in edges:
        ra, rb = root(a), root(b)
        if ra != rb:
            parent[ra] = rb
            groups -= 1
    return groups
