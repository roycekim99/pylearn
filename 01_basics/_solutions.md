# Solutions — 01 Basics

Try for 15 minutes before peeking. Several exercises have more than one good
answer; these are idiomatic ones.

## 01_hello_variables.py

```python
def ex_describe(value) -> str:
    return f"{value} is a {type(value).__name__}"

def ex_celsius_to_fahrenheit(c: float) -> float:
    return c * 9 / 5 + 32

def ex_swap_pair(pair: tuple) -> tuple:
    a, b = pair
    return b, a                     # or: return pair[::-1]

def ex_parse_and_add(a: str, b: str) -> int:
    return int(a) + int(b)
```

## 02_numbers.py

```python
def ex_is_even(n: int) -> bool:
    return n % 2 == 0

def ex_seconds_to_hms(total: int) -> tuple:
    hours, rest = divmod(total, 3600)
    minutes, seconds = divmod(rest, 60)
    return hours, minutes, seconds

def ex_safe_average(numbers: list) -> float:
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)

def ex_money_total(prices: list) -> str:
    from decimal import Decimal
    total = sum(Decimal(p) for p in prices)
    return f"{total:.2f}"           # Decimal supports the format spec too
```

## 03_strings.py

```python
def ex_initials(full_name: str) -> str:
    return "".join(part[0].upper() + "." for part in full_name.split())

def ex_is_palindrome(word: str) -> bool:
    w = word.lower()
    return w == w[::-1]

def ex_mask_secret(secret: str) -> str:
    if len(secret) <= 4:
        return secret
    return "*" * (len(secret) - 4) + secret[-4:]

def ex_table_row(host: str, ip: str, up: bool) -> str:
    return f"{host:<12}{ip:<15}{'UP' if up else 'DOWN'}"
```

## 04_input_output.py

```python
def ex_join_with_pipes(items: list) -> str:
    return " | ".join(str(item) for item in items)

def ex_parse_int_or_default(raw: str, default: int) -> int:
    cleaned = raw.strip()
    return int(cleaned) if cleaned.isdigit() else default

def ex_progress_bar(done: int, total: int, width: int = 10) -> str:
    filled = round(done / total * width)
    bar = "#" * filled + "." * (width - filled)
    return f"[{bar}] {round(done / total * 100)}%"
```

## 05_truthiness_and_comparison.py

```python
def ex_truthy_count(values: list) -> int:
    return sum(1 for v in values if v)       # or: sum(bool(v) for v in values)

def ex_first_truthy(values: list, default=None):
    return next((v for v in values if v), default)

def ex_in_range(value, low, high) -> bool:
    return low <= value <= high

def ex_coalesce(value, default):
    return default if value is None else value
```
