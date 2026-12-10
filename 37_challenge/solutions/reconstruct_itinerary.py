"""
Reconstruct Itinerary: worked solution

Idea: you need a path that uses every edge once (an Euler path). Keep flying to
the alphabetically smallest unused destination. When you get stuck, that airport
belongs at the end of what is left, so write it down and step back. Reverse the
written list at the end.

Time: O(E log E). Space: O(E).

Usual mistake: always taking the smallest destination and never stepping back,
which strands you at a dead end. Plain backtracking is correct but can take
exponential time.
"""
from collections import defaultdict


def find_itinerary(tickets: list[list[str]]) -> list[str]:
    flights: defaultdict[str, list[str]] = defaultdict(list)
    for src, dst in sorted(tickets, reverse=True):
        flights[src].append(dst)      # smallest destination ends up last
    stack, route = ["JFK"], []
    while stack:
        if flights[stack[-1]]:
            stack.append(flights[stack[-1]].pop())
        else:
            route.append(stack.pop())
    return route[::-1]
