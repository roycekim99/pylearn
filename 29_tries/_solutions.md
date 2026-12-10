# Solutions

```python
def ex_nest(paths_in):
    root = {}
    for path in paths_in:
        node = root
        for part in path.split("/"):
            node = node.setdefault(part, {})
    return root


def ex_prefix_counts(words, prefix):
    root = {"count": 0, "next": {}}
    for word in words:
        node = root
        node["count"] += 1
        for ch in word:
            node = node["next"].setdefault(ch, {"count": 0, "next": {}})
            node["count"] += 1
    node = root
    for ch in prefix:
        node = node["next"].get(ch)
        if node is None:
            return 0
    return node["count"]


def ex_suggest(words, typed):
    root = {}
    for word in words:
        node = root
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = word
    node = root
    for ch in typed:
        node = node.get(ch)
        if node is None:
            return []

    def collect(here):
        out = [here["$"]] if "$" in here else []
        for key in sorted(k for k in here if k != "$"):
            out += collect(here[key])
        return out

    return collect(node)
```
