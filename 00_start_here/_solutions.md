# Solutions — 00 Start here

Try for 15 minutes before peeking.

## 01_how_this_works.py

```python
def ex_greeting() -> str:
    return "hello, pylearn"

def ex_double(n: int) -> int:
    return n * 2

def ex_last_host(hosts: list) -> str:
    return hosts[-1]
```

## 02_everything_is_an_object.py

```python
def ex_same_object(x, y) -> bool:
    return x is y

def ex_safe_append(items: list, value) -> list:
    return items + [value]          # + builds a new list; items is untouched
    # also fine: new = items.copy(); new.append(value); return new

def ex_type_name(obj) -> str:
    return type(obj).__name__
```
