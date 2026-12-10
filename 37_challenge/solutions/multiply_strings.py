"""
Multiply Strings: worked solution

Idea: do it like on paper. Digit i times digit j lands in position i + j, counting
from the right. Add everything up first, carrying as you go.

Time: O(m * n). Space: O(m + n).

Usual mistake: leaving leading zeros in the answer, so that "0" comes out as "000".
"""


def multiply(num1: str, num2: str) -> str:
    places = [0] * (len(num1) + len(num2))
    for i, a in enumerate(reversed(num1)):
        for j, b in enumerate(reversed(num2)):
            places[i + j] += int(a) * int(b)
            places[i + j + 1] += places[i + j] // 10
            places[i + j] %= 10
    return "".join(map(str, reversed(places))).lstrip("0") or "0"
