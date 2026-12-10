"""
Evaluate Reverse Polish Notation: worked solution

Idea: push numbers on a stack. When you meet an operator, pop two values, apply
it and push the result. The first value you pop is the right-hand operand.

Time: O(n). Space: O(n).

Usual mistake: using //, which rounds down, so -7 // 2 gives -4 and the answer
here is -3. int(a / b) drops the fraction. Also, "-11".isdigit() is False, so
test for the operators and treat everything else as a number.
"""
from operator import add, mul, sub


def eval_rpn(tokens: list[str]) -> int:
    operations = {"+": add, "-": sub, "*": mul, "/": lambda a, b: int(a / b)}
    stack: list[int] = []
    for token in tokens:
        if token in operations:
            right = stack.pop()
            left = stack.pop()
            stack.append(operations[token](left, right))
        else:
            stack.append(int(token))
    return stack[-1]
