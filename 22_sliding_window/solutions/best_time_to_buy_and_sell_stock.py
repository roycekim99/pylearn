"""
Best Time to Buy and Sell Stock: worked solution

Idea: walk through the days and remember the cheapest price so far. For
each day, see what you would earn by selling today.

Time: O(n). Space: O(1).

Usual mistake: taking `max(prices) - min(prices)`. The highest price may come before
the lowest one, and you cannot sell before you buy.
"""


def max_profit(prices: list[int]) -> int:
    cheapest = prices[0]
    best = 0
    for price in prices:
        cheapest = min(cheapest, price)
        best = max(best, price - cheapest)
    return best
