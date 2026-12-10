# Linked lists

A Python list keeps its items in a row, so `items[500]` is instant. A linked
list is a chain of small objects, and each one only knows the next one. You
will rarely build one at work, but working with them teaches you how names and
references behave, and interviews ask about them often.

Goals:
- build a node class and walk a chain without losing your place
- change `next` links in the right order
- use a dummy node so the front of the list needs no special case
- draw the nodes on paper before you move any links

Read `01_nodes_and_links.py`, then try the problems in this order:

1. reverse_linked_list
2. merge_two_sorted_lists
3. linked_list_cycle
4. remove_nth_node_from_end_of_list
5. reorder_list
6. merge_k_sorted_lists
