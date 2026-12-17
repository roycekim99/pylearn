# Solutions — 04 Functions

Try each exercise for 15 minutes before reading. These are *one* correct
answer each, not the only one.

## 01_defining_and_calling.py

```python
def ex_c_to_f(celsius):
    return celsius * 9 / 5 + 32

def ex_describe(name, role="worker"):
    return f"{name} ({role})"

def ex_stats(nums):
    return min(nums), max(nums), sum(nums) / len(nums)

def ex_make_url(host, port=80, scheme="http"):
    default = {"http": 80, "https": 443}.get(scheme)
    if port == default:
        return f"{scheme}://{host}"
    return f"{scheme}://{host}:{port}"
```

## 02_args_kwargs.py

```python
def ex_longest(*words):
    return max(words, key=len) if words else ""

def ex_html(name, **attrs):
    if not attrs:
        return f"<{name}>"
    inner = " ".join(f'{k}="{v}"' for k, v in attrs.items())
    return f"<{name} {inner}>"

def ex_connect(host, *, port=22, user="admin"):   # the `*` is the whole point
    return f"{user}@{host}:{port}"

def ex_call(fn, args, kwargs):
    return fn(*args, **kwargs)
```

## 03_scope_and_closures.py

```python
def ex_make_counter(start=0):
    count = start
    def tick():
        nonlocal count
        count += 1
        return count
    return tick

def ex_make_adders(ns):
    return [lambda x, n=n: x + n for n in ns]
    # or a factory:
    # def make(n): return lambda x: x + n
    # return [make(n) for n in ns]

def ex_append_safe(item, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket

def ex_make_accumulator(start):
    total = start
    def acc(x):
        nonlocal total
        total += x
        return total
    return acc
```

## 04_lambda_and_higher_order.py

```python
def ex_sort_by_last_char(words):
    return sorted(words, key=lambda w: w[-1])

def ex_longest_word(words):
    return max(words, key=len)

def ex_make_power(n):
    return lambda x: x ** n

def ex_apply_n(fn, n, x):
    for _ in range(n):
        x = fn(x)
    return x

def ex_sort_hosts(hosts):
    return [h["name"] for h in sorted(hosts, key=lambda h: (-h["load"], h["name"]))]
```

## 05_recursion.py

```python
def ex_power(base, exp):
    if exp == 0:
        return 1
    return base * ex_power(base, exp - 1)

def ex_flatten_deep(nested):
    out = []
    for x in nested:
        if isinstance(x, list):
            out.extend(ex_flatten_deep(x))
        else:
            out.append(x)
    return out

def ex_count_leaves(tree):
    return sum(ex_count_leaves(v) if isinstance(v, dict) else 1 for v in tree.values())

def ex_path_to(tree, target):
    for k, v in tree.items():
        if v == target:
            return [k]
        if isinstance(v, dict):
            sub = ex_path_to(v, target)
            if sub is not None:
                return [k] + sub
    return None
```

## 06_type_hints_intro.py

```python
def ex_annotated_add(a: int, b: int) -> int:
    return a + b

def ex_first_or_none(items: list[str]) -> str | None:
    return items[0] if items else None

def ex_param_hints(fn) -> dict:
    return {k: v for k, v in fn.__annotations__.items() if k != "return"}

def ex_parse_port(text: str) -> int | None:
    if not text.isdigit():
        return None
    value = int(text)
    return value if 1 <= value <= 65535 else None
```
