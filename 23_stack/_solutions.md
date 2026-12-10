# Solutions: 01_stack.py

Try each exercise for 15 minutes first.

```python
def ex_backspace(keys):
    typed = []
    for key in keys:
        if key != "<":
            typed.append(key)
        elif typed:
            typed.pop()
    return "".join(typed)


def ex_browser(actions):
    pages = ["home"]
    for action in actions:
        if action != "back":
            pages.append(action)
        elif len(pages) > 1:
            pages.pop()
    return pages[-1]


def ex_simplify_path(path):
    parts = []
    for name in path.split("/"):
        if name == "..":
            if parts:
                parts.pop()
        elif name not in ("", "."):
            parts.append(name)
    return "/" + "/".join(parts)
```
