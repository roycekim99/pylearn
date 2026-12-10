"""
Generate Parentheses: worked solution

Idea: build the string one bracket at a time. You may add "(" while you have
used fewer than n of them. You may add ")" while there is an open bracket
waiting for it. Every string built this way is valid.

Time and space: proportional to the number of answers times n.

Usual mistake: starting from the answers for n - 1 and wrapping or joining
them. That misses strings such as "(())(())" and can make repeats.
"""


def generate_parenthesis(n: int) -> list[str]:
    out: list[str] = []

    def build(text: str, opened: int, closed: int) -> None:
        if closed == n:
            out.append(text)
            return
        if opened < n:
            build(text + "(", opened + 1, closed)
        if closed < opened:
            build(text + ")", opened, closed + 1)

    build("", 0, 0)
    return out
