# Solutions: 33_greedy

Try for 15 minutes before you read these.

## 01_greedy_choices.py

```python
def ex_max_songs(lengths: list, minutes: int) -> int:
    count = 0
    for length in sorted(lengths):
        if length > minutes:
            break
        minutes -= length
        count += 1
    return count

def ex_boats(weights: list, limit: int) -> int:
    ordered = sorted(weights)
    light, heavy, boats = 0, len(ordered) - 1, 0
    while light <= heavy:
        if ordered[light] + ordered[heavy] <= limit:
            light += 1
        heavy -= 1
        boats += 1
    return boats

def ex_can_give_change(bills: list) -> bool:
    fives = tens = 0
    for bill in bills:
        if bill == 5:
            fives += 1
        elif bill == 10:
            fives, tens = fives - 1, tens + 1
        elif tens:
            fives, tens = fives - 1, tens - 1
        else:
            fives -= 3
        if fives < 0:
            return False
    return True
```
