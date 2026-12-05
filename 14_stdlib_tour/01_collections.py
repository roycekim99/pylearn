"""
collections: Counter, defaultdict, deque, namedtuple & co

The `collections` module is where you look when a plain list or dict starts
to feel clumsy. You should be comfortable with dicts, tuples and loops
(Chapter 03). This lesson covers Counter, defaultdict, deque, namedtuple,
ChainMap and OrderedDict, plus the one trap each of them hides.
In real code these replace dozens of lines of "if key not in d: d[key] = []".
"""

from collections import ChainMap, Counter, OrderedDict, defaultdict, deque, namedtuple

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Counter: a dict that counts
# ===========================================================================
section("1. Counter: a dict that counts")

# Counter takes any iterable and tallies it. It IS a dict subclass.
log_levels = ["INFO", "WARN", "INFO", "ERROR", "INFO", "WARN"]
counts = Counter(log_levels)
demo("counts")
demo("counts['INFO']")
demo("counts['FATAL']")                 # missing key -> 0, not KeyError!
demo("counts.most_common(2)")           # top-n as (item, count) pairs
demo("counts.total()")                  # 3.10+

# Counter supports arithmetic. Subtraction DROPS results <= 0 (multiset semantics).
yesterday = Counter(INFO=1, WARN=5)
demo("counts + yesterday")
demo("counts - yesterday")              # WARN: 2-5 = -3 -> gone
demo("counts & yesterday")              # min of each
demo("counts | yesterday")              # max of each
note("most_common() breaks ties by first insertion — handy for deterministic output.")

# ===========================================================================
# 2. defaultdict and the factory trap
# ===========================================================================
section("2. defaultdict and the factory trap")

# The argument is a FACTORY: a zero-arg callable that builds the default.
by_rack = defaultdict(list)
for host, rack in [("storage-01", "A"), ("gateway-01", "A"), ("app-01", "B")]:
    by_rack[rack].append(host)          # no 'if rack not in by_rack' needed
demo("dict(by_rack)")

# Trap 1: it must be CALLABLE. Passing an empty list is a TypeError.
demo("defaultdict([])")

# Trap 2: merely READING a missing key creates it. Membership tests lie afterwards.
hits = defaultdict(int)
demo("hits['storage-01']")                     # 0 ... and now 'storage-01' is in the dict
demo("'storage-01' in hits")
note("Use d.get(key) or 'key in d' BEFORE touching d[key] if you only want to peek.")

# ===========================================================================
# 3. deque: fast at both ends
# ===========================================================================
section("3. deque: fast at both ends")

# list.pop(0) is O(n) — every element shifts. deque does it in O(1).
recent = deque(maxlen=3)                # bounded: oldest falls off automatically
for reading in [21.5, 21.7, 22.0, 22.4]:
    recent.append(reading)
demo("recent")                          # 21.5 is gone
demo("recent.maxlen")

dq = deque(["storage-01", "gateway-01", "app-01", "build-01"])
dq.appendleft("router")
demo("dq.popleft()")
dq.rotate(1)                            # positive: items move right, last wraps to front
demo("dq")
dq.rotate(-2)
demo("dq")
demo("dq[1]")                           # indexing works, but is O(n) in the middle
note("deque = 'double-ended queue', pronounced 'deck'. Perfect for sliding windows.")

# ===========================================================================
# 4. namedtuple: tuples with names
# ===========================================================================
section("4. namedtuple: tuples with names")

# A lightweight record: immutable, indexable, unpackable, with attribute access.
Sensor = namedtuple("Sensor", ["name", "room", "celsius"])
s = Sensor("dht22", "garage", 18.5)
demo("s.room")
demo("s[2]")
name, room, temp = s                    # unpacking works like any tuple
demo("s._asdict()")
demo("s._replace(celsius=19.0)")        # returns a NEW tuple (immutable!)
demo("setattr(s, 'celsius', 20)")       # AttributeError: tuples are immutable
note("Prefer @dataclass (Chapter 09) when you need mutation or methods;",
     "namedtuple when you want a tuple that documents itself.")

# ===========================================================================
# 5. ChainMap: layered lookup
# ===========================================================================
section("5. ChainMap: layered lookup")

# Lookup walks the maps left to right; the first hit wins. No copying happens.
defaults = {"port": 22, "user": "admin", "timeout": 5}
cli_args = {"port": 2222}
cfg = ChainMap(cli_args, defaults)
demo("cfg['port']")
demo("cfg['user']")
cfg["timeout"] = 30                     # writes ALWAYS go to the first map
demo("cli_args")
demo("defaults['timeout']")             # untouched
demo("cfg.new_child({'user': 'pi'})['user']")

# ===========================================================================
# 6. OrderedDict: still useful for move_to_end
# ===========================================================================
section("6. OrderedDict: still useful for move_to_end")

# Since 3.7 plain dicts keep insertion order, so OrderedDict is rarely needed.
# Two things it still does that dict doesn't:
od = OrderedDict(a=1, b=2, c=3)
od.move_to_end("a")                     # LRU caches are built on exactly this
demo("list(od)")
od.move_to_end("c", last=False)
demo("list(od)")
demo("od.popitem(last=False)")          # pop from the front
demo("OrderedDict(x=1, y=2) == OrderedDict(y=2, x=1)")   # order-sensitive
demo("dict(x=1, y=2) == dict(y=2, x=1)")                 # plain dict: order-blind

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_top_words(text: str, n: int) -> list:
    """
    Return the n most common words in `text` as (word, count) pairs, case-
    insensitive, ties broken by first appearance.
    ex_top_words("a b A c b a", 2) -> [('a', 3), ('b', 2)]
    ex_top_words("", 3) -> []
    """
    todo()


def ex_group_by_first_letter(words: list) -> dict:
    """
    Group words by their first letter, keeping order inside each group.
    Return a PLAIN dict (hint: build with defaultdict, convert at the end).
    ex_group_by_first_letter(["storage-01", "switch", "gateway-01"]) -> {'s': ['storage-01', 'switch'], 'g': ['gateway-01']}
    ex_group_by_first_letter([]) -> {}
    """
    todo()


def ex_last_n_lines(lines: list, n: int) -> list:
    """
    Return the last n items of `lines` using a bounded deque (not slicing).
    If n is larger than the list, return everything. n == 0 -> [].
    ex_last_n_lines(["a", "b", "c", "d"], 2) -> ['c', 'd']
    """
    todo()


def ex_rotate_schedule(hosts: list, k: int) -> list:
    """
    Rotate the list right by k (negative k rotates left), returning a new list.
    ex_rotate_schedule(["storage-01", "gateway-01", "app-01"], 1) -> ['app-01', 'storage-01', 'gateway-01']
    ex_rotate_schedule(["storage-01", "gateway-01", "app-01"], -1) -> ['gateway-01', 'app-01', 'storage-01']
    ex_rotate_schedule([], 3) -> []
    """
    todo()


def ex_merge_settings(defaults: dict, user: dict) -> dict:
    """
    Return a plain dict where `user` values override `defaults`, without
    modifying either input. Hint: ChainMap, then dict(...).
    ex_merge_settings({"port": 22, "tls": False}, {"port": 443}) -> {'port': 443, 'tls': False}
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("top_words", ex_top_words, [("a", 3), ("b", 2)], "a b A c b a", 2)
check("top_words empty", ex_top_words, [], "", 3)
check("group_by_first_letter", ex_group_by_first_letter,
      {"s": ["storage-01", "switch"], "g": ["gateway-01"]}, ["storage-01", "switch", "gateway-01"])
check("group_by_first_letter is plain dict",
      lambda: type(ex_group_by_first_letter(["x"])) is dict, True)
check("last_n_lines", ex_last_n_lines, ["c", "d"], ["a", "b", "c", "d"], 2)
check("last_n_lines n too big", ex_last_n_lines, ["a", "b"], ["a", "b"], 5)
check("last_n_lines zero", ex_last_n_lines, [], ["a", "b"], 0)
check("rotate right", ex_rotate_schedule, ["app-01", "storage-01", "gateway-01"], ["storage-01", "gateway-01", "app-01"], 1)
check("rotate left", ex_rotate_schedule, ["gateway-01", "app-01", "storage-01"], ["storage-01", "gateway-01", "app-01"], -1)
check("rotate empty", ex_rotate_schedule, [], [], 3)
base = {"port": 22, "tls": False}
check("merge_settings", ex_merge_settings, {"port": 443, "tls": False}, base, {"port": 443})
check("merge_settings left inputs alone",
      lambda: (ex_merge_settings(base, {"port": 443}), base)[1], {"port": 22, "tls": False})

summary()
