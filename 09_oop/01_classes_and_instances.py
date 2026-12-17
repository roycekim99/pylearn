"""
Classes and instances: __init__, self, two kinds of attribute

A class is a factory for objects plus a shared namespace for the functions
that work on them. This lesson covers the class statement, `__init__` and
`self`, instance attributes versus class attributes (and the lookup order
between them), methods as plain functions, `__dict__`/`vars()`, and the
famous mutable-class-attribute trap. You should know functions, dicts and
"names vs objects" from chapter 00. In real code most bugs with classes are
one of two things: mutating shared state by accident, or forgetting that
`self.x = ...` creates an instance attribute that *shadows* a class one.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. A class, an instance, and self
# ===========================================================================
section("1. A class, an instance, and self")


class Sensor:
    """A temperature sensor on the server room network."""

    # __init__ runs right after the object is created. Its job: set up the
    # instance's attributes. `self` IS the new object; Python passes it for you.
    def __init__(self, name: str, unit: str = "C"):
        self.name = name          # instance attribute: lives on THIS object
        self.unit = unit
        self.readings: list[float] = []

    def record(self, value: float) -> None:
        self.readings.append(value)

    def latest(self) -> float | None:
        return self.readings[-1] if self.readings else None


cpu = Sensor("cpu-temp")          # Sensor.__init__(cpu, "cpu-temp") happens here
cpu.record(61.5)
cpu.record(63.0)
demo("cpu.name, cpu.unit")
demo("cpu.latest()")
demo("type(cpu)")
demo("isinstance(cpu, Sensor)")
# `self` is only a convention. The method is a plain function on the class:
demo("Sensor.latest(cpu)")        # explicit self — identical to cpu.latest()
demo("Sensor.latest")             # a function ...
demo("cpu.latest")                # ... a *bound method*: function + self glued together
demo("cpu.latest.__self__ is cpu")

# ===========================================================================
# 2. Instance attributes vs class attributes
# ===========================================================================
section("2. Instance attributes vs class attributes")


class Host:
    domain = "lab.local"          # class attribute: ONE value shared by every Host
    created = 0                   # class attribute used as a counter

    def __init__(self, name):
        self.name = name          # instance attribute: per object
        Host.created += 1         # update the SHARED counter via the class


storage_01, gateway_01 = Host("storage-01"), Host("gateway-01")
demo("storage_01.domain, gateway_01.domain")  # found on the class
demo("Host.created")
# Lookup order: instance __dict__ first, then the class, then base classes.
demo("'domain' in vars(storage_01)")     # not on the instance
demo("'domain' in vars(Host)")
# Changing the class attribute changes it for all instances that have not
# shadowed it:
Host.domain = "home.arpa"
demo("storage_01.domain, gateway_01.domain")
# But assigning THROUGH an instance creates a NEW instance attribute that
# shadows the class one — only for that instance. Classic confusion.
storage_01.domain = "storage-01.special"
demo("storage_01.domain, gateway_01.domain, Host.domain")
demo("vars(storage_01)")                 # now has its own 'domain'
del storage_01.domain                    # remove the shadow; the class value shows again
demo("storage_01.domain")

# ===========================================================================
# 3. The mutable class attribute trap
# ===========================================================================
section("3. The mutable class attribute trap")


class Playlist:
    tracks = []                   # BUG: one list shared by ALL playlists

    def add(self, title):
        self.tracks.append(title) # self.tracks finds the CLASS list and mutates it


morning, gym = Playlist(), Playlist()
morning.add("Blue in Green")
demo("gym.tracks")                # gym got morning's song!
demo("morning.tracks is gym.tracks")
note("`self.tracks.append` does not assign to self.tracks; it mutates the",
     "object found by lookup — the class list. Immutable class attributes",
     "(numbers, strings, tuples) are safe because 'changing' them rebinds.")


class FixedPlaylist:
    def __init__(self):
        self.tracks = []          # a fresh list per instance, made in __init__

    def add(self, title):
        self.tracks.append(title)


a, b = FixedPlaylist(), FixedPlaylist()
a.add("So What")
demo("b.tracks")
demo("a.tracks is b.tracks")

# ===========================================================================
# 4. __dict__ and vars(): objects are dicts with manners
# ===========================================================================
section("4. __dict__ and vars(): objects are dicts with manners")

demo("vars(cpu)")                 # vars(obj) returns obj.__dict__
demo("cpu.__dict__ is vars(cpu)")
# Attributes can be added or removed at any time (dynamic, like a dict):
cpu.location = "app-01"
demo("vars(cpu)['location']")
demo("getattr(cpu, 'missing', 'n/a')")
demo("cpu.missing")               # AttributeError — shown, not crashed
demo("hasattr(cpu, 'record')")    # methods are found via the class
demo("'record' in vars(cpu), 'record' in vars(Sensor)")
note("Idiom: setattr(obj, name, value) / getattr(obj, name) / delattr for",
     "attribute names you only know at runtime (config loading, ORMs).")

# ===========================================================================
# 5. Class attributes as defaults and constants
# ===========================================================================
section("5. Class attributes as defaults and constants")


class Retry:
    MAX_ATTEMPTS = 3              # UPPER_CASE: a constant for the whole class
    delay = 1.0                   # a default that instances may override

    def __init__(self, delay=None):
        if delay is not None:
            self.delay = delay    # shadows the class default only when given


demo("Retry().delay, Retry(0.2).delay")
demo("Retry.MAX_ATTEMPTS")
demo("Retry.__name__, Retry.__doc__")
demo("[k for k in vars(Retry) if not k.startswith('__')]")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

class Counter:
    """A counter that starts at `start` and can be incremented."""

    def __init__(self, start: int = 0):
        todo()                    # store the starting value as self.value

    def increment(self, by: int = 1) -> None:
        todo()                    # add `by` to self.value


def ex_count_to(n: int) -> int:
    """
    Create a Counter(), call increment() n times, return its .value.
    ex_count_to(3) -> 3; ex_count_to(0) -> 0.
    """
    todo()


class Tracker:
    """Counts how many Tracker instances have EVER been created."""
    created = 0                   # class attribute, shared

    def __init__(self):
        todo()                    # bump the shared counter (hint: Tracker.created, not self.created)


def ex_track(n: int) -> int:
    """
    Create n Tracker instances and return Tracker.created afterwards. Because
    the counter is shared and never reset, two calls accumulate:
    ex_track(3) -> 3, then ex_track(2) -> 5.
    """
    todo()


class Device:
    """Fix the shared-tags bug: each Device must get its OWN tag list."""
    tags = []                     # <- wrong on purpose; move this into __init__

    def __init__(self, name: str):
        self.name = name

    def add_tag(self, tag: str) -> None:
        self.tags.append(tag)


def ex_independent_tags() -> tuple[list, list]:
    """
    Create two Devices, add the tag "ssd" to the FIRST only, and return
    (first.tags, second.tags). Expected: (["ssd"], []). You will need to fix
    the Device class above for this to pass.
    """
    todo()


def ex_instance_attrs(obj) -> dict:
    """
    Return a COPY of obj's instance attributes as a dict (not the class
    ones). For s = Sensor("x"): ex_instance_attrs(s) ->
    {"name": "x", "unit": "C", "readings": []}. Mutating the returned dict
    must not affect obj. Hint: vars() and dict.copy().
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("count_to 3", ex_count_to, 3, 3)
check("count_to 0", ex_count_to, 0, 0)
check("track first batch", ex_track, 3, 3)
check("track accumulates", ex_track, 5, 2)
check("independent_tags", ex_independent_tags, (["ssd"], []))
s = Sensor("x")
check("instance_attrs", ex_instance_attrs, {"name": "x", "unit": "C", "readings": []}, s)
check("instance_attrs is a copy",
      lambda: (ex_instance_attrs(s).pop("name"), "name" in vars(s))[1], True)

summary()
