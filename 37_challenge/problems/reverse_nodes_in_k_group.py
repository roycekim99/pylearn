"""
Reverse Nodes in k-Group (LeetCode 25)
Pattern: Linked list

You get the head of a linked list and an integer `k`. Reverse the first k
nodes, then the next k, and so on. If fewer than k nodes remain at the end,
leave them as they are. Return the new head. You must move the nodes by
changing their `next` pointers. Writing new values into the nodes does not
count.

Examples:
    1 -> 2 -> 3 -> 4 -> 5, k = 2   ->  2 -> 1 -> 4 -> 3 -> 5
    1 -> 2 -> 3 -> 4 -> 5, k = 3   ->  3 -> 2 -> 1 -> 4 -> 5

Constraints:
    1 <= k <= n <= 5000, where n is the number of nodes
    0 <= node.val <= 1000
"""
from toolkit import ListNode, build_list, check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def reverse_k_group(head: ListNode, k: int) -> ListNode:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(values, k):
        head = build_list(values)
        original = {}
        node = head
        while node:
            original[node] = node.val
            node = node.next
        node = solve(head, k)
        out = []
        while node and len(out) <= len(values):
            if original.get(node) != node.val:
                return "use the original nodes and keep their values"
            out.append(node.val)
            node = node.next
        return out

    check("example: pairs with one left over", run, [2, 1, 4, 3, 5], [1, 2, 3, 4, 5], 2)
    check("example: threes with two left over", run, [3, 2, 1, 4, 5], [1, 2, 3, 4, 5], 3)
    check("k = 1 changes nothing", run, [1, 2, 3], [1, 2, 3], 1)
    check("k equals the length", run, [4, 3, 2, 1], [1, 2, 3, 4], 4)
    check("one node", run, [9], [9], 1)
    check("length is a multiple of k", run, [3, 2, 1, 6, 5, 4], [1, 2, 3, 4, 5, 6], 3)
    check("a short tail stays in order", run, [4, 3, 2, 1, 5, 6, 7], [1, 2, 3, 4, 5, 6, 7], 4)
    check("repeated values", run, [1, 0, 1, 0], [0, 1, 0, 1], 2)
    check("600 nodes in pairs", run, [i ^ 1 for i in range(600)], list(range(600)), 2)


run_problem(tests, reverse_k_group)
