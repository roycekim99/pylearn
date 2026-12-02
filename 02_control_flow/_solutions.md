# Solutions — 02 Control flow

Try each exercise for 15 minutes before reading. These are *one* correct
answer each, not the only one.

## 01_if_elif_else.py

```python
def ex_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    return "F"

def ex_fizzbuzz_one(n):
    if n % 15 == 0:          # test the combined case FIRST, or it never fires
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)

def ex_clamp(x, lo, hi):
    return lo if x < lo else hi if x > hi else x   # or: max(lo, min(x, hi))

def ex_describe_temp(celsius):
    if celsius is None:       # guard clause; `if not celsius` would catch 0.0 too
        return "no reading"
    if celsius <= 0:
        return "freezing"
    if celsius < 15:
        return "cold"
    if celsius < 28:
        return "warm"
    return "hot"
```

## 02_while_loops.py

```python
def ex_digit_sum(n):
    total = 0
    while n:                  # 0 is falsy, so the loop ends at 0
        total += n % 10
        n //= 10
    return total

def ex_collatz_length(n):
    steps = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps += 1
    return steps

def ex_first_repeat(items):
    seen = []
    i = 0
    while i < len(items):
        if items[i] in seen:
            return items[i]
        seen.append(items[i])
        i += 1
    return None

def ex_smallest_power(base, limit):
    if base <= 1:             # 1**k is never > limit >= 1; 0/negatives misbehave
        return None
    k = 0
    while base ** k <= limit:
        k += 1
    return k
```

## 03_for_loops.py

```python
def ex_total_load(loads):
    total = 0
    for v in loads.values():
        total += v
    return total

def ex_index_of_max(nums):
    best = None
    for i, n in enumerate(nums):
        if best is None or n > nums[best]:
            best = i
    return best

def ex_pair_up(names, ips):
    return [f"{n}={ip}" for n, ip in zip(names, ips)]

def ex_first_missing(expected, present):
    for item in expected:
        if item not in present:
            return item
    else:
        return "all present"

def ex_transpose(grid):
    if not grid:
        return []
    out = []
    for c in range(len(grid[0])):
        out.append([row[c] for row in grid])
    return out
    # or simply: return [list(col) for col in zip(*grid)]
```

## 04_match_statement.py

```python
def ex_status_class(code):
    match code:
        case int(c) if 200 <= c <= 299:
            return "success"
        case 301 | 302 | 307 | 308:
            return "redirect"
        case int(c) if 400 <= c <= 499:
            return "client error"
        case int(c) if 500 <= c <= 599:
            return "server error"
        case _:
            return "unknown"

def ex_run_command(parts):
    match parts:
        case []:
            return "empty"
        case ["ls"]:
            return "listing"
        case ["ping", host]:
            return f"pinging {host}"
        case ["cp", src, dst]:
            return f"copy {src} -> {dst}"
        case _:
            return "unknown"

def ex_event_summary(event):
    match event:
        case {"type": "login", "user": u}:
            return f"{u} logged in"
        case {"type": "error", "code": c}:
            return f"error {c}"
        case {"type": "error"}:
            return "error ?"
        case _:
            return "ignored"
```

## 05_walrus_and_flow_idioms.py

```python
def ex_first_long_word(words, n):
    return next((w for w in words if len(w) > n), None)

def ex_squares_below(limit):
    out, i = [], 0
    while (sq := i * i) < limit:
        out.append(sq)
        i += 1
    return out

def ex_lengths_over(words, n):
    return {w: ln for w in words if (ln := len(w)) > n}

def ex_port_report(ports):
    if not ports:
        return "none"
    if all(p < 1024 for p in ports):
        return "all privileged"
    if all(p >= 1024 for p in ports):
        return "all user"
    return "mixed"
```
