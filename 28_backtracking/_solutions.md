# Solutions

```python
def ex_bit_strings(n):
    if n == 0:
        return [""]
    return [bit + rest for bit in "01" for rest in ex_bit_strings(n - 1)]


def ex_no_double_rest(n):
    out = []

    def extend(plan):
        if len(plan) == n:
            out.append(plan)
            return
        if not plan.endswith("R"):
            extend(plan + "R")
        extend(plan + "T")

    extend("")
    return out


def ex_dice_rolls(dice, total):
    out, rolls = [], []

    def extend(left):
        if len(rolls) == dice:
            if left == 0:
                out.append(rolls.copy())
            return
        for face in range(1, 7):
            rolls.append(face)
            extend(left - face)
            rolls.pop()

    extend(total)
    return out
```
