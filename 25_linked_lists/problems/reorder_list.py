"""
Reorder List (LeetCode 143)
Pattern: Linked list

You get `head`, the first node of a linked list. Rearrange the nodes so they
alternate between the front and the back: first, last, second, second to last,
and so on until every node is used once.

Change the list in place by moving the `next` links. Do not change any `val`,
and do not return anything.

Examples:
    1 -> 2 -> 3 -> 4        becomes  1 -> 4 -> 2 -> 3
    1 -> 2 -> 3 -> 4 -> 5   becomes  1 -> 5 -> 2 -> 4 -> 3

Constraints:
    1 <= number of nodes <= 50_000
    1 <= node.val <= 1_000
"""
from toolkit import ListNode, build_list, check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def reorder_list(head: ListNode | None) -> None:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(values):
        head = build_list(values)
        original = {}
        node = head
        while node:
            original[node] = node.val
            node = node.next
        solve(head)
        out, node = [], head
        while node and len(out) <= len(values):
            out.append(node.val)
            node = node.next
        if any(n.val != val for n, val in original.items()):
            return "you changed a val; move the next links instead"
        return out

    check("example: even length", run, [1, 4, 2, 3], [1, 2, 3, 4])
    check("example: odd length", run, [1, 5, 2, 4, 3], [1, 2, 3, 4, 5])
    check("one node", run, [9], [9])
    check("two nodes stay as they are", run, [1, 2], [1, 2])
    check("three nodes", run, [1, 3, 2], [1, 2, 3])
    check("repeated values", run, [2, 1000, 2, 2, 1, 2], [2, 2, 1, 2, 2, 1000])
    n = 50_000
    values = [i % 1000 + 1 for i in range(n)]
    expected = [values[i // 2] if i % 2 == 0 else values[n - 1 - i // 2] for i in range(n)]
    check_fast("longest list", run, expected, values)


run_problem(tests, reorder_list)
