# Solutions — 00 Start here

Try for 15 minutes before peeking.

## 01_check_your_setup.py

```python
def ex_new_enough(version: tuple) -> bool:
    return tuple(version[:2]) >= (3, 12)

def ex_in_venv(prefix: str, base_prefix: str) -> bool:
    return prefix != base_prefix

def ex_lesson_files(names: list) -> list:
    return sorted(n for n in names
                  if n[:2].isdigit() and n[2:3] == "_" and n.endswith(".py"))
```

## 02_how_this_works.py

```python
def ex_greeting() -> str:
    return "hello, pylearn"

def ex_double(n: int) -> int:
    return n * 2

def ex_last_host(hosts: list) -> str:
    return hosts[-1]
```

## 03_everything_is_an_object.py

```python
def ex_same_object(x, y) -> bool:
    return x is y

def ex_safe_append(items: list, value) -> list:
    return items + [value]          # + builds a new list; items is untouched
    # also fine: new = items.copy(); new.append(value); return new

def ex_type_name(obj) -> str:
    return type(obj).__name__
```
