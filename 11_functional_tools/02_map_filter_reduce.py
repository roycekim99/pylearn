"""
map, filter, reduce — and when a comprehension is better

map() and filter() apply a function across an iterable *lazily*. reduce()
folds a sequence into one value. You should know comprehensions (Chapter 03)
and generators (Chapter 10). In real code you will mostly write
comprehensions, reach for map/filter when you already have the function in
hand, and almost never need reduce — sum/min/max/any/all cover it. The
`operator` module supplies the small functions these tools want.
"""

from functools import reduce
import math
import operator
from operator import itemgetter, attrgetter, methodcaller

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. map() is lazy
# ===========================================================================
section("1. map() is lazy")

hosts = ["storage-01", "gateway-01", "app-01"]

# map(fn, iterable) returns a map OBJECT, not a list. Nothing has run yet.
upper = map(str.upper, hosts)
demo("upper")
demo("type(upper)")

# It yields values when you iterate. list() pulls them all.
demo("list(upper)")
# ... and like any iterator it is now exhausted. Second pass is empty!
demo("list(upper)")
note("A map object is an iterator: one pass only. Wrap in list() if you",
     "need it twice, or just write a list comprehension.")

# map can take several iterables; it stops at the shortest.
demo("list(map(operator.add, [1, 2, 3], [10, 20]))")

# ===========================================================================
# 2. filter() keeps items where fn(item) is truthy
# ===========================================================================
section("2. filter() keeps items where fn(item) is truthy")

temps = [21.5, 0.0, 19.0, 23.8, None, 18.2]

demo("list(filter(lambda t: t is not None and t > 20, temps))")

# filter(None, ...) is an idiom: drop falsy items (0, '', None, [] ...).
demo("list(filter(None, temps))")
note("Note how filter(None, ...) also removed the 0.0 reading. Falsy != missing.")

# ===========================================================================
# 3. map/filter vs comprehensions
# ===========================================================================
section("3. map/filter vs comprehensions")

# Same job, three spellings. Pick the one that reads best:
demo("list(map(len, hosts))")                       # function already exists: map is clean
demo("[len(h) for h in hosts]")                     # comprehension is equally clear
demo("list(map(lambda h: h + '.lan', hosts))")      # lambda inside map -> clunky
demo("[h + '.lan' for h in hosts]")                 # comprehension wins

# Combining map AND filter is where comprehensions really win:
demo("list(map(str.upper, filter(lambda h: len(h) > 6, hosts)))")
demo("[h.upper() for h in hosts if len(h) > 6]")
note("Rule of thumb: map(existing_function, xs) is fine.",
     "map(lambda ..., xs) or map+filter together -> write a comprehension.",
     "Need laziness? A generator expression (x for x in ...) is lazy too.")

# ===========================================================================
# 4. functools.reduce folds a sequence into one value
# ===========================================================================
section("4. functools.reduce folds a sequence into one value")

# reduce(fn, seq) calls fn(acc, item) repeatedly: ((1+2)+3)+4
demo("reduce(operator.add, [1, 2, 3, 4])")
demo("reduce(lambda acc, x: acc * x, [1, 2, 3, 4, 5])")

# The optional initial value is the accumulator's starting point. Without it
# an empty sequence raises TypeError; with it you get the initial back.
demo("reduce(operator.add, [], 0)")
demo("reduce(operator.add, [])")

# Reduce can do anything a loop can — which is exactly the problem: the
# reader has to mentally run the accumulator. Compare:
packets = [{"host": "storage-01", "bytes": 120}, {"host": "gateway-01", "bytes": 80},
           {"host": "storage-01", "bytes": 300}]

def add_bytes(totals, pkt):
    totals[pkt["host"]] = totals.get(pkt["host"], 0) + pkt["bytes"]
    return totals

demo("reduce(add_bytes, packets, {})")

# The same as a plain loop. Longer in lines, but you read it top to bottom.
totals = {}
for pkt in packets:
    totals[pkt["host"]] = totals.get(pkt["host"], 0) + pkt["bytes"]
demo("totals")
note("Guido removed reduce from builtins in Python 3 on purpose.",
     "Use it when the fold IS the idea (e.g. composing functions); else loop.")

# ===========================================================================
# 5. The better reduce: sum / min / max / any / all / math.prod
# ===========================================================================
section("5. The better reduce: sum / min / max / any / all / math.prod")

values = [3, 9, 1, 12, 5]
demo("sum(values)")
demo("max(values)")
demo("math.prod([1, 2, 3, 4, 5])")          # product, no reduce needed (3.8+)
demo("any(v > 10 for v in values)")          # short-circuits: stops at first True
demo("all(v > 0 for v in values)")

# key= lets min/max compare by a derived value and return the ORIGINAL item.
demo("max(hosts, key=len)")
demo("min(packets, key=lambda p: p['bytes'])")

# Empty input: min/max raise unless you supply default=. sum of empty is 0.
demo("max([])")
demo("max([], default='none')")
demo("sum([])")
demo("any([]), all([])")                     # vacuous truth: all([]) is True!

# ===========================================================================
# 6. The operator module: functions for the operators
# ===========================================================================
section("6. The operator module: functions for the operators")

# Instead of lambda a, b: a + b, use operator.add. Faster and named.
demo("operator.add(2, 3)")
demo("operator.mul(4, 5)")
demo("reduce(operator.mul, range(1, 6))")

# itemgetter(key) builds a function that does obj[key]. Perfect as key=.
rows = [("storage-01", 71.5), ("app-01", 48.0), ("gateway-01", 55.2)]
demo("sorted(rows, key=itemgetter(1))")
demo("itemgetter(0)(rows[1])")
demo("list(map(itemgetter('host'), packets))")
demo("itemgetter(0, 1)(rows[0])")            # several keys -> a tuple

# attrgetter does obj.attr; it even follows dotted paths.
class Sensor:
    def __init__(self, name, value):
        self.name, self.value = name, value
    def label(self, unit="C"):
        return f"{self.name}={self.value}{unit}"

sensors = [Sensor("cpu", 71.5), Sensor("gpu", 48.0)]
demo("[s.name for s in sorted(sensors, key=attrgetter('value'))]")
demo("attrgetter('__class__.__name__')(sensors[0])")

# methodcaller calls a method by name, with fixed extra arguments.
demo("list(map(methodcaller('label'), sensors))")
demo("list(map(methodcaller('label', unit='F'), sensors))")
demo("list(map(methodcaller('strip', '.'), ['.storage-01.', 'gateway-01.']))")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_lengths(words: list[str]) -> list[int]:
    """Return the length of each word, using map (not a comprehension).
    ex_lengths(["storage-01", "app-01"]) -> [10, 6].  Empty input -> []."""
    todo()


def ex_online_names(hosts: list[dict]) -> list[str]:
    """
    Each host is {"name": str, "status": "up" | "down"}. Return the names of
    the hosts whose status is "up", in order, using filter + map or a
    comprehension — your call, but keep it one expression.
    ex_online_names([{"name": "storage-01", "status": "up"},
                     {"name": "gateway-01", "status": "down"}]) -> ["storage-01"]
    """
    todo()


def ex_product(nums: list[float]) -> float:
    """Multiply all numbers together with functools.reduce + operator.mul.
    ex_product([2, 3, 4]) -> 24.  Empty list -> 1 (hint: initial value)."""
    todo()


def ex_hottest(readings: list[tuple[str, float]]) -> str:
    """
    readings is a list of (host, temperature). Return the host with the
    highest temperature. Use max with an itemgetter key, then take the name.
    ex_hottest([("storage-01", 71.5), ("app-01", 48.0)]) -> "storage-01".
    Empty list -> "" (hint: default=).
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("lengths", ex_lengths, [10, 6], ["storage-01", "app-01"])
check("lengths empty", ex_lengths, [], [])
check("online_names", ex_online_names, ["storage-01", "app-01"],
      [{"name": "storage-01", "status": "up"}, {"name": "gateway-01", "status": "down"},
       {"name": "app-01", "status": "up"}])
check("product", ex_product, 24, [2, 3, 4])
check("product empty", ex_product, 1, [])
check("hottest", ex_hottest, "storage-01", [("storage-01", 71.5), ("app-01", 48.0), ("gateway-01", 55.2)])
check("hottest empty", ex_hottest, "", [])

summary()
