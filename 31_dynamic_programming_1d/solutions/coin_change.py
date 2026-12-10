"""
Coin Change: worked solution

Idea: build the answer for every amount from 0 up. The best count for amount
a is 1 plus the best count for a - coin, taken over every coin that fits.

Time: O(amount * len(coins)). Space: O(amount).

Usual mistake: taking the largest coin as often as you can. With coins 1, 3, 4 and
amount 6 that gives 4+1+1, while 3+3 uses fewer coins.
"""


def coin_change(coins: list[int], amount: int) -> int:
    impossible = amount + 1
    best = [0] + [impossible] * amount
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a and best[a - coin] + 1 < best[a]:
                best[a] = best[a - coin] + 1
    return best[amount] if best[amount] != impossible else -1
