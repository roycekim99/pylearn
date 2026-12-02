"""
Dicts: key -> value, in insertion order

Creating and reading dicts, `get`/`setdefault`, iteration with `.items()`,
merging with `|`, live views, nested dicts, the counting pattern and the
`dict.fromkeys` sharing trap. You should know lists and tuples. Dicts are
how Python represents JSON, config, counters, caches and object attributes
— reading a Python codebase is mostly reading dict manipulation.
"""

from collections import Counter

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Creating and reading
# ===========================================================================
section("1. Creating and reading")

ips = {"nas": "10.47.1.5", "raspi": "10.47.1.3"}
demo("ips['nas']")
demo("ips['hp2']")                   # missing key -> KeyError
demo("'hp2' in ips")                 # membership tests KEYS (fast)
demo("dict(nas='10.47.1.5')")        # keyword form (keys must be identifiers)
demo("dict([('a', 1), ('b', 2)])")   # from pairs
demo("dict(zip(['a', 'b'], [1, 2]))")
demo("{}")                           # empty DICT (not an empty set!)
demo("len(ips)")

# ===========================================================================
# 2. get and setdefault: missing keys without crashes
# ===========================================================================
section("2. get and setdefault: missing keys without crashes")

demo("ips.get('hp2')")               # None instead of KeyError
demo("ips.get('hp2', 'unknown')")    # or your own default
demo("ips")                          # get() never modifies the dict

# setdefault(key, default) RETURNS the value, inserting default first if
# the key was missing. It's the basis of the grouping pattern below.
groups = {}
groups.setdefault("lan", []).append("nas")
groups.setdefault("lan", []).append("raspi")
groups.setdefault("wifi", []).append("tcon")
demo("groups")

# ===========================================================================
# 3. Adding, changing, removing
# ===========================================================================
section("3. Adding, changing, removing")

ips["hp2"] = "10.47.1.30"            # insert
ips["nas"] = "10.47.1.50"            # overwrite
demo("ips")
demo("ips.pop('hp2')")               # remove and return
demo("ips.pop('hp2', None)")         # safe pop with default
demo("ips.pop('hp2')")               # no default -> KeyError
del ips["raspi"]
ips.update({"jetson": "10.47.1.31", "nas": "10.47.1.5"})   # merge in place
demo("ips")
demo("ips.popitem()")                # removes the LAST inserted pair
demo("ips")

# ===========================================================================
# 4. Iteration, order and views
# ===========================================================================
section("4. Iteration, order and views")

loads = {"nas": 0.4, "raspi": 1.7, "jetson": 3.2}
for name in loads:                   # iterating a dict yields KEYS
    print(f"  key: {name}")
for name, load in loads.items():     # (key, value) tuples, unpacked
    print(f"  {name}: {load}")
demo("list(loads.keys())")
demo("list(loads.values())")
demo("max(loads, key=loads.get)")    # key with the largest value
note("Since 3.7 dicts keep INSERTION order. Not sorted order — insertion.")

# .keys()/.values()/.items() are live VIEWS, not copies:
keys = loads.keys()
loads["hp2"] = 0.1
demo("keys")                         # already contains 'hp2'
demo("loads.keys() & {'nas', 'pve'}")   # key views support set operations

# Changing the SIZE of a dict while iterating it is an error:
def delete_while_iterating(d):
    for k in d:
        if d[k] > 1:
            del d[k]
demo("delete_while_iterating(dict(loads))")
demo("{k: v for k, v in loads.items() if v <= 1}")   # build a new one instead

# ===========================================================================
# 5. Merging
# ===========================================================================
section("5. Merging")

defaults = {"port": 22, "user": "royce", "timeout": 5}
override = {"port": 2222, "timeout": 30}
demo("defaults | override")          # 3.9+: new dict, RIGHT side wins
demo("override | defaults")          # order matters
demo("{**defaults, **override}")     # older spelling, same result
merged = dict(defaults)
merged |= override                   # in-place merge
demo("merged")
demo("defaults")                     # untouched by | (but update() would change it)

# ===========================================================================
# 6. Nested dicts
# ===========================================================================
section("6. Nested dicts")

config = {"net": {"dns": ["1.1.1.1", "8.8.8.8"], "mtu": 1500}, "name": "nas"}
demo("config['net']['dns'][0]")
demo("config['net'].get('gateway', 'n/a')")
demo("config.get('wifi', {}).get('ssid')")   # chained get survives missing levels
demo("config['wifi']['ssid']")               # chained [] does not

# ===========================================================================
# 7. Counting, and the fromkeys sharing trap
# ===========================================================================
section("7. Counting, and the fromkeys sharing trap")

words = "nas raspi nas hp2 nas raspi".split()
counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1 # the manual counting idiom
demo("counts")
demo("Counter(words)")               # the stdlib does it for you (ch 14)
demo("Counter(words).most_common(1)")

# dict.fromkeys(keys, value) gives every key the SAME value object.
# Fine for immutables, a trap for lists:
buckets = dict.fromkeys(["lan", "wifi"], [])
buckets["lan"].append("nas")
demo("buckets")                      # wifi got it too — one shared list
demo("buckets['lan'] is buckets['wifi']")
buckets = {k: [] for k in ["lan", "wifi"]}   # a fresh list per key
buckets["lan"].append("nas")
demo("buckets")

# Keys must be hashable: strings, numbers, tuples yes; lists, dicts no.
demo("{[1, 2]: 'x'}")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_invert(d: dict) -> dict:
    """Swap keys and values. ex_invert({'a': 1, 'b': 2}) -> {1: 'a', 2: 'b'}.
    Assume values are unique and hashable. {} -> {}."""
    todo()


def ex_word_count(text: str) -> dict:
    """
    Count words (split on whitespace, case-insensitive) with the get()
    counting idiom — don't import Counter here. ex_word_count('Nas nas hp2')
    -> {'nas': 2, 'hp2': 1}. Empty string -> {}.
    """
    todo()


def ex_group_by_first_letter(words: list) -> dict:
    """
    Group words by their first letter, keeping input order inside each
    group. ex_group_by_first_letter(['nas', 'hp2', 'nvr']) ->
    {'n': ['nas', 'nvr'], 'h': ['hp2']}. Use setdefault — and NOT
    dict.fromkeys(..., []).
    """
    todo()


def ex_deep_get(d: dict, path: list, default=None):
    """
    Follow a list of keys through nested dicts; return default if any
    key is missing or an intermediate value isn't a dict.
    ex_deep_get({'net': {'mtu': 1500}}, ['net', 'mtu']) -> 1500
    ex_deep_get({'net': {'mtu': 1500}}, ['net', 'x', 'y'], 0) -> 0
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("invert", ex_invert, {1: "a", 2: "b"}, {"a": 1, "b": 2})
check("invert empty", ex_invert, {}, {})
check("word_count", ex_word_count, {"nas": 2, "hp2": 1}, "Nas nas hp2")
check("word_count empty", ex_word_count, {}, "")
check("group_by_first_letter", ex_group_by_first_letter,
      {"n": ["nas", "nvr"], "h": ["hp2"]}, ["nas", "hp2", "nvr"])
check("group_by_first_letter independent lists",
      lambda: ex_group_by_first_letter(["a1", "b1"])["a"] is not ex_group_by_first_letter(["a1", "b1"])["b"],
      True)
check("deep_get found", ex_deep_get, 1500, {"net": {"mtu": 1500}}, ["net", "mtu"])
check("deep_get missing", ex_deep_get, 0, {"net": {"mtu": 1500}}, ["net", "x", "y"], 0)
check("deep_get through non-dict", ex_deep_get, None, {"net": 5}, ["net", "mtu"])

summary()
