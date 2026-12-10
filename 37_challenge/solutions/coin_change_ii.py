"""
Coin Change II: worked solution

Idea: `ways[a]` is the number of combinations that make amount a. Take one coin
value at a time and add `ways[a - coin]` into `ways[a]`.

Time: O(len(coins) * amount). Space: O(amount).

Usual mistake: looping over amounts on the outside and coins on the inside. That counts
1+2 and 2+1 separately.
"""


def change(amount: int, coins: list[int]) -> int:
    ways = [1] + [0] * amount
    for coin in coins:
        for a in range(coin, amount + 1):
            ways[a] += ways[a - coin]
    return ways[amount]
