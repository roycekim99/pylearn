"""
Dunder methods: plug your objects into Python's syntax

`len(x)`, `x == y`, `x + y`, `x[0]`, `for a in x`, `if x:`, `x()` — each is
Python calling a double-underscore method on your object. This lesson covers
`__repr__` vs `__str__`, the `__eq__`/`__hash__` contract, `__len__` and
`__getitem__` (which make an object iterable and sliceable), `__bool__`,
`__add__`/`__radd__`, ordering via `functools.total_ordering`, and `__call__`.
You should know lesson 01. Good dunders are what make a class feel built-in.
"""

from functools import total_ordering

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. __repr__ is for you, __str__ is for users
# ===========================================================================
section("1. __repr__ is for you, __str__ is for users")


class Reading:
    def __init__(self, host, celsius):
        self.host, self.celsius = host, celsius

    def __repr__(self):
        # Goal: unambiguous, ideally valid Python that recreates the object.
        return f"Reading({self.host!r}, {self.celsius!r})"

    def __str__(self):
        # Goal: pretty. Falls back to __repr__ if you don't define it.
        return f"{self.host}: {self.celsius}°C"


r = Reading("storage-01", 41.5)
demo("repr(r)")
demo("str(r)")
demo("f'{r}  {r!r}'")          # f-strings/print use __str__ unless you ask for !r
demo("[r]")                    # containers ALWAYS use repr of their elements
note("Always write __repr__; without it logs show <Reading object at 0x...>.")

# ===========================================================================
# 2. __eq__ and __hash__ come as a pair
# ===========================================================================
section("2. __eq__ and __hash__ come as a pair")


class IPv4:
    def __init__(self, text):
        self.octets = tuple(int(p) for p in text.split("."))

    def __eq__(self, other):
        if not isinstance(other, IPv4):
            return NotImplemented   # "I don't know" — lets Python try other.__eq__
        return self.octets == other.octets


a, b = IPv4("10.20.1.5"), IPv4("10.20.1.5")
demo("a == b, a is b")         # value equality now works ...
demo("a == '10.20.1.5'")       # NotImplemented both ways -> identity fallback -> False
demo("{a, b}")                 # ... but defining __eq__ silently set __hash__ = None!
note("Rule: objects that compare equal MUST hash equal. Python protects you by",
     "making the class unhashable; add a __hash__ built from the same fields.")


class HashableIPv4(IPv4):
    def __hash__(self):
        return hash(self.octets)


demo("len({HashableIPv4('1.1.1.1'), HashableIPv4('1.1.1.1')})")

# ===========================================================================
# 3. __len__, __getitem__, __contains__, __bool__
# ===========================================================================
section("3. __len__, __getitem__, __contains__, __bool__")


class Playlist:
    def __init__(self, *titles):
        self._titles = list(titles)

    def __len__(self):
        return len(self._titles)

    def __getitem__(self, index):
        # Delegating to the list means ints AND slices both work for free.
        return self._titles[index]


p = Playlist("So What", "Blue in Green", "All Blues")
demo("len(p), p[0], p[-1]")
demo("p[1:]")                   # the slice object is passed straight through
demo("p[10]")                   # IndexError from the list — exactly what `for` needs
# No __iter__ defined, yet iteration works: the *legacy sequence protocol*
# calls __getitem__ with 0, 1, 2, ... until IndexError.
demo("[t.upper() for t in p]")
demo("'All Blues' in p")        # `in` also falls back to that scan
demo("bool(p), bool(Playlist())")  # no __bool__ -> uses __len__ -> empty is falsy
note("Define __contains__ when membership can beat a scan (sets, ranges);",
     "define __bool__ when truthiness is not simply 'non-empty'.")

# ===========================================================================
# 4. Arithmetic: __add__, __radd__, and NotImplemented
# ===========================================================================
section("4. Arithmetic: __add__, __radd__, and NotImplemented")


class Bytes:
    def __init__(self, n):
        self.n = n

    def __repr__(self):
        return f"Bytes({self.n})"

    def __add__(self, other):                   # self + other
        if isinstance(other, Bytes):
            return Bytes(self.n + other.n)
        if isinstance(other, int):
            return Bytes(self.n + other)
        return NotImplemented                   # let the OTHER operand try

    def __radd__(self, other):                  # other + self, when other gave up
        return self.__add__(other)


demo("Bytes(10) + Bytes(5)")
demo("5 + Bytes(10)")           # int.__add__ returns NotImplemented -> Bytes.__radd__
demo("Bytes(1) + 'x'")          # both sides refuse -> TypeError with a good message
demo("sum([Bytes(1), Bytes(2)])")  # sum starts at 0: 0 + Bytes(1) needs __radd__
note("Return NotImplemented (don't raise) for types you don't handle.",
     "Siblings: __sub__, __mul__/__rmul__, __iadd__ for +=, __neg__, __matmul__.")

# ===========================================================================
# 5. Ordering with total_ordering, and __call__
# ===========================================================================
section("5. Ordering with total_ordering, and __call__")


@total_ordering                 # write __eq__ + ONE of < <= > >= ; it fills in the rest
class Version:
    def __init__(self, text):
        self.parts = tuple(int(x) for x in text.split("."))

    def __eq__(self, other):
        return isinstance(other, Version) and self.parts == other.parts

    def __lt__(self, other):
        return self.parts < other.parts         # tuples compare lexicographically


vs = [Version("3.12.1"), Version("3.9.2"), Version("3.12.0")]
demo("[v.parts for v in sorted(vs)]")
demo("Version('3.9') >= Version('3.10')")      # __ge__ was generated for us
demo("sorted(['3.9', '3.10'])")                # plain strings get this WRONG


class RateLimiter:                              # a callable object with memory
    def __init__(self, limit):
        self.limit, self.seen = limit, 0

    def __call__(self, request):
        self.seen += 1
        return "ok" if self.seen <= self.limit else "429 slow down"


allow = RateLimiter(2)
demo("[allow('r1'), allow('r2'), allow('r3')]")
demo("callable(allow)")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

@total_ordering
class Money:
    """Whole cents, so 1.10 + 2.20 is exact. Money(150) is 1.50."""

    def __init__(self, cents: int):
        self.cents = cents

    def __repr__(self) -> str:
        todo()                    # 'Money(150)'

    def __eq__(self, other) -> bool:
        todo()                    # same cents; NotImplemented for non-Money

    def __hash__(self) -> int:
        todo()

    def __lt__(self, other) -> bool:
        todo()

    def __add__(self, other):
        todo()                    # Money + Money, and Money + 0 (so sum() works)

    def __radd__(self, other):
        todo()


def ex_money_total(cents: list[int]) -> int:
    """Build Money objects and add them with the BUILT-IN sum() (no start
    argument); return total cents. ex_money_total([150, 250]) -> 400; [] -> 0.
    Note: sum([]) is the plain int 0, not a Money, so handle that case."""
    todo()


def ex_money_unique(cents: list[int]) -> int:
    """Number of DISTINCT amounts: len(set(Money(c) for c in cents)).
    ex_money_unique([1, 2, 1]) -> 2."""
    todo()


def ex_money_sorted(cents: list[int]) -> str:
    """repr(sorted(Money objects)): ex_money_sorted([5, 1]) -> '[Money(1), Money(5)]'."""
    todo()


class Deck:
    """52 cards '2S'..'AS', then H, C, D. Make it a sequence (len + index)."""
    ranks, suits = "23456789TJQKA", "SHCD"

    def __init__(self):
        self._cards = [r + s for s in self.suits for r in self.ranks]

    def __len__(self) -> int:
        todo()

    def __getitem__(self, i):
        todo()


def ex_deck_slice(start: int, stop: int) -> list[str]:
    """Return Deck()[start:stop] as a list. ex_deck_slice(0, 3) -> ['2S','3S','4S'].
    Edge: ex_deck_slice(50, 60) -> ['KD', 'AD'] (slicing never raises)."""
    todo()


def ex_deck_has(card: str) -> bool:
    """`card in Deck()` WITHOUT defining __contains__ (section 3 shows why it
    works). ex_deck_has('AS') -> True, ex_deck_has('1S') -> False."""
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("money_total", ex_money_total, 400, [150, 250])
check("money_total empty", ex_money_total, 0, [])
check("money_unique", ex_money_unique, 2, [1, 2, 1])
check("money_sorted", ex_money_sorted, "[Money(1), Money(5)]", [5, 1])
check("deck_slice start", ex_deck_slice, ["2S", "3S", "4S"], 0, 3)
check("deck_slice tail", ex_deck_slice, ["KD", "AD"], 50, 60)
check("deck_has yes", ex_deck_has, True, "AS")
check("deck_has no", ex_deck_has, False, "1S")

summary()
