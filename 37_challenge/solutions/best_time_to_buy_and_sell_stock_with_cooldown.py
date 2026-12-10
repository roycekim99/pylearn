"""
Best Time to Buy and Sell Stock with Cooldown: worked solution

Idea: at the end of a day you are in one of three states: holding a share, just
sold, or free to buy. Each state's best money comes from the previous day's
states.

Time: O(n). Space: O(1).

Usual mistake: adding up every rise in price, which ignores the day of rest after a sale.
"""


def max_profit(prices: list[int]) -> int:
    holding, sold, free = float("-inf"), float("-inf"), 0
    for p in prices:
        holding, sold, free = max(holding, free - p), holding + p, max(free, sold)
    return max(sold, free)
