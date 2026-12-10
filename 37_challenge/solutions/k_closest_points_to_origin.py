"""
K Closest Points to Origin: worked solution

Idea: compare squared distances, x*x + y*y. The order is the same as with the
square root. heapq.nsmallest keeps a heap of size k for you.

Time: O(n log k). Space: O(k).

Usual mistake: using abs(x) + abs(y) as the distance. That is a different
measure and picks different points.
"""
import heapq


def k_closest(points: list[list[int]], k: int) -> list[list[int]]:
    return heapq.nsmallest(k, points, key=lambda p: p[0] * p[0] + p[1] * p[1])
