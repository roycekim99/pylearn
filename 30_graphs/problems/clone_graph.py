"""
Clone Graph (LeetCode 133)
Pattern: Graphs

You get one node of a connected, undirected graph. Each GraphNode has a `val`
and a list `neighbors`. Return a deep copy of the whole graph: new nodes with
the same values and the same connections, none of them shared with the
original. Return the copy of the node you were given. If you get None, return
None.

Examples:
    a square 1-2-3-4-1  ->  a new square with the same values
    None                ->  None

Constraints:
    0 <= number of nodes <= 100
    1 <= val <= 100, every node has a different val
    no repeated edges and no edge from a node to itself
    the graph is connected, and you are given the node with val 1
"""
from toolkit import GraphNode, check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def clone_graph(node: GraphNode | None) -> GraphNode | None:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def build(adjacent):
        """[[2], [1]] means node 1 is linked to 2 and node 2 to 1."""
        nodes = [GraphNode(i + 1) for i in range(len(adjacent))]
        for node, links in zip(nodes, adjacent):
            node.neighbors = [nodes[v - 1] for v in links]
        return nodes

    def read(start):
        """Every node object reachable from start."""
        seen, stack = {id(start): start}, [start]
        while stack:
            for other in stack.pop().neighbors:
                if id(other) not in seen:
                    seen[id(other)] = other
                    stack.append(other)
        return list(seen.values())

    def as_lists(nodes):
        return [sorted(n.val for n in node.neighbors)
                for node in sorted(nodes, key=lambda n: n.val)]

    def copy_of(adjacent):
        original = build(adjacent)
        result = solve(original[0])
        if result is None or result.val != 1:
            return "did not return the copy of node 1"
        copied = read(result)
        if {id(n) for n in copied} & {id(n) for n in original}:
            return "the copy still points at original nodes"
        if len(copied) != len(original):
            return f"expected {len(original)} nodes, got {len(copied)}"
        if as_lists(original) != adjacent:
            return "the original graph was changed"
        return as_lists(copied)

    def empty():
        return solve(None)

    def same(name, adjacent):
        check(name, copy_of, adjacent, adjacent)

    same("example: a square", [[2, 4], [1, 3], [2, 4], [1, 3]])
    check("example: empty graph", empty, None)
    same("a single node", [[]])
    same("two linked nodes", [[2], [1]])
    same("a triangle", [[2, 3], [1, 3], [1, 2]])
    same("a straight line", [[2], [1, 3], [2, 4], [3]])
    same("one hub with many spokes", [[2, 3, 4, 5], [1], [1], [1], [1]])
    same("100 nodes all linked to each other",
         [[v for v in range(1, 101) if v != u] for u in range(1, 101)])


run_problem(tests, clone_graph)
