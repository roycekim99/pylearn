"""
Network Delay Time: worked solution

Idea: Dijkstra's method. Always take the unfinished machine with the earliest
arrival time from a heap. That time is final. The answer is the last one taken,
if every machine was reached.

Time: O(E log E). Space: O(E).

Usual mistake: plain breadth-first search, which counts links and ignores how
long each one takes.
"""
import heapq
from collections import defaultdict


def network_delay_time(times: list[list[int]], n: int, k: int) -> int:
    links: defaultdict[int, list] = defaultdict(list)
    for u, v, w in times:
        links[u].append((v, w))
    arrived: dict[int, int] = {}
    heap = [(0, k)]
    while heap:
        time, node = heapq.heappop(heap)
        if node not in arrived:
            arrived[node] = time
            for nxt, w in links[node]:
                if nxt not in arrived:
                    heapq.heappush(heap, (time + w, nxt))
    return max(arrived.values()) if len(arrived) == n else -1
