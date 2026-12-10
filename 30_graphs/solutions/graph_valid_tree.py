"""
Graph Valid Tree: worked solution

Idea: a tree with n nodes has exactly n - 1 edges. If the count is right, you
only need to check that you can reach every node from node 0, because a loop
would use up an edge that some other node needs.

Time: O(n + edges). Space: O(n + edges).

Usual mistake: checking only the edge count, or only for loops. Both pieces
(count and reachability) are needed.
"""


def valid_tree(n: int, edges: list[list[int]]) -> bool:
    if len(edges) != n - 1:
        return False
    linked: list[list[int]] = [[] for _ in range(n)]
    for a, b in edges:
        linked[a].append(b)
        linked[b].append(a)
    seen = {0}
    stack = [0]
    while stack:
        for other in linked[stack.pop()]:
            if other not in seen:
                seen.add(other)
                stack.append(other)
    return len(seen) == n
