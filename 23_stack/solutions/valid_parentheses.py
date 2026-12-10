"""
Valid Parentheses: worked solution

Idea: push every opening bracket on a stack. A closing bracket must match
the one on top. At the end the stack must be empty.

Time: O(n). Space: O(n).

Usual mistake: counting each kind of bracket, which accepts "([)]". Also check that
the stack is not empty before popping, and that nothing is left at the end.
"""


def is_valid(s: str) -> bool:
    opener = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for char in s:
        if char not in opener:
            stack.append(char)
        elif not stack or stack.pop() != opener[char]:
            return False
    return not stack
