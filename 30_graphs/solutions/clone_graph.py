"""
Clone Graph: worked solution

Idea: keep a dict from each original node to its copy. Visit every node once.
When you see a neighbour for the first time, make its copy and queue it. Then
link the copies together.

Time: O(nodes + edges). Space: O(nodes).

Usual mistake: copying a neighbour each time you meet it. In a graph with a
loop that never ends, or gives you several copies of one node.
"""
from toolkit import GraphNode


def clone_graph(node: GraphNode | None) -> GraphNode | None:
    if node is None:
        return None
    copies = {node: GraphNode(node.val)}
    stack = [node]
    while stack:
        current = stack.pop()
        for other in current.neighbors:
            if other not in copies:
                copies[other] = GraphNode(other.val)
                stack.append(other)
            copies[current].neighbors.append(copies[other])
    return copies[node]
