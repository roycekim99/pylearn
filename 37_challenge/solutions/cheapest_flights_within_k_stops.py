"""
Cheapest Flights Within K Stops: worked solution

Idea: Bellman-Ford with a limit. After round i you know the cheapest price to
each city using at most i flights. Do k + 1 rounds, and in each round read from
the previous prices and write into a copy.

Time: O((k + 1) * flights). Space: O(n).

Usual mistake: updating the prices in place, which lets several flights be taken
in one round. Dijkstra's method with one "visited" set per city also fails.
"""


def find_cheapest_price(n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
    prices = [float("inf")] * n
    prices[src] = 0
    for _ in range(k + 1):
        new = prices[:]
        for a, b, cost in flights:
            if prices[a] + cost < new[b]:
                new[b] = prices[a] + cost
        prices = new
    return -1 if prices[dst] == float("inf") else prices[dst]
