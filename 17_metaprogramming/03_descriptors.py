"""
Descriptors: the protocol behind property, methods and ORMs

A descriptor is any object that defines __get__, __set__ or __delete__ and
lives as a *class* attribute. When you access `instance.attr`, Python asks
the descriptor instead of returning the raw object. Functions are
descriptors (that is how `self` gets filled in); property, classmethod,
staticmethod, cached_property and every ORM field are descriptors. You
should know chapter 09 and lesson 02. Why it matters: once you can read
the protocol, dataclasses, pydantic, SQLAlchemy and Django stop being magic.
"""

from functools import cached_property

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. The protocol: __get__ / __set__ / __set_name__
# ===========================================================================
section("1. The protocol: __get__ / __set__ / __set_name__")


class Verbose:
    """A descriptor that narrates every access."""

    def __set_name__(self, owner, name):      # called once at class creation (3.6+)
        self.name = name                      # so the descriptor knows its own name
        print(f"      __set_name__: attached as {owner.__name__}.{name}")

    def __get__(self, instance, owner):
        # instance is None when accessed on the class: Host.port
        print(f"      __get__ (instance={instance is not None})")
        if instance is None:
            return self
        return instance.__dict__.get(self.name, "unset")

    def __set__(self, instance, value):
        print(f"      __set__ {self.name} = {value!r}")
        instance.__dict__[self.name] = value  # store on the instance, NOT on self


class Host:
    port = Verbose()                           # class attribute -> descriptor active


h = Host()
demo("h.port")
h.port = 22
demo("h.port")
demo("Host.port")                              # class access -> instance is None
demo("vars(h)")
note("The descriptor is shared by all instances; per-instance state must",
     "go in instance.__dict__ (or a WeakKeyDictionary). Storing on self",
     "is the #1 descriptor bug: every Host would share one port.")

# ===========================================================================
# 2. Data vs non-data descriptors (lookup precedence)
# ===========================================================================
section("2. Data vs non-data descriptors (lookup precedence)")

# data descriptor     = has __set__ (or __delete__)   -> wins over instance dict
# non-data descriptor = only __get__                  -> instance dict wins


class NonData:
    def __get__(self, instance, owner):
        return "from descriptor"


class Data:
    def __get__(self, instance, owner):
        return f"descriptor sees {instance.__dict__.get('d')!r}"

    def __set__(self, instance, value):
        instance.__dict__["d"] = f"stored {value}"


class Box:
    nd = NonData()
    d = Data()


b = Box()
b.__dict__["nd"] = "from instance dict"       # shadow it directly
demo("b.nd")                                  # instance dict wins for non-data
b.__dict__["d"] = "from instance dict"
demo("b.d")                                   # data descriptor still wins (and can peek)
b.d = 5                                       # goes through __set__, not the dict
demo("b.d")
note("Full order for obj.x: data descriptor on type -> obj.__dict__ ->",
     "non-data descriptor / plain class attr -> __getattr__.")

# ===========================================================================
# 3. Functions, property, classmethod, staticmethod are descriptors
# ===========================================================================
section("3. Functions, property, classmethod, staticmethod are descriptors")


class Playlist:
    def __init__(self, *songs):
        self._songs = list(songs)

    def play(self):
        return f"playing {self._songs[0]}"

    @property
    def count(self):
        return len(self._songs)

    @classmethod
    def empty(cls):
        return cls()

    @staticmethod
    def valid_title(t):
        return bool(t.strip())


p = Playlist("Reckoner")
# A plain function has __get__. Accessing it via an instance calls
# function.__get__(instance, owner), which returns a *bound method*.
demo("hasattr(Playlist.play, '__get__')")
demo("Playlist.__dict__['play']")             # raw function in the class dict
demo("p.play")                                # bound method: self filled in
demo("Playlist.play.__get__(p, Playlist)()")  # doing the binding by hand
demo("p.play.__self__ is p")
demo("p.play.__func__ is Playlist.play")
# property: data descriptor (has __set__, which raises if no setter)
demo("type(Playlist.__dict__['count']).__name__")
demo("p.count")
demo("setattr(p, 'count', 3)")               # same as  p.count = 3
# classmethod binds cls; staticmethod binds nothing. Both are descriptors.
demo("Playlist.__dict__['empty'].__get__(None, Playlist)")
demo("Playlist.valid_title('  ')")
note("'Methods' are not a separate kind of thing in Python. They are",
     "functions that got bound by the descriptor protocol on access.")

# ===========================================================================
# 4. A validated field descriptor (what ORMs and pydantic do)
# ===========================================================================
section("4. A validated field descriptor (what ORMs and pydantic do)")


class Typed:
    def __init__(self, kind, *, minimum=None):
        self.kind, self.minimum = kind, minimum

    def __set_name__(self, owner, name):
        self.name = name
        self.slot = "_" + name                 # where we stash the value

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.slot)

    def __set__(self, instance, value):
        if not isinstance(value, self.kind):
            raise TypeError(f"{self.name} must be {self.kind.__name__}, got {type(value).__name__}")
        if self.minimum is not None and value < self.minimum:
            raise ValueError(f"{self.name} must be >= {self.minimum}")
        setattr(instance, self.slot, value)


class Reading:
    sensor = Typed(str)
    celsius = Typed(float, minimum=-273.15)

    def __init__(self, sensor, celsius):
        self.sensor = sensor                   # goes through Typed.__set__
        self.celsius = celsius


r = Reading("cpu", 61.5)
demo("r.celsius")
demo("Reading('cpu', '61')")
demo("Reading('cpu', -300.0)")
r.celsius = 70.0
demo("vars(r)")
note("One descriptor class, reused for every field. That reuse is the",
     "whole point: validation logic lives in one place, not in 20 setters.")

# ===========================================================================
# 5. cached_property: a non-data descriptor that caches
# ===========================================================================
section("5. cached_property: a non-data descriptor that caches")


class Catalog:
    def __init__(self, n):
        self.n = n

    @cached_property
    def index(self):                            # computed once per instance
        print("      building index...")
        return {i: f"item-{i}" for i in range(self.n)}


c = Catalog(3)
demo("len(c.index)")
demo("len(c.index)")                            # no 'building' message: cached
demo("'index' in vars(c)")                      # stored in instance dict ...
del c.index                                      # ... so del clears the cache
demo("len(c.index)")
note("cached_property has only __get__, so after the first access the",
     "instance dict wins (section 2) and the descriptor is never asked again.",
     "That is the non-data rule used as a feature.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_make_positive_descriptor():
    """
    Return a descriptor CLASS (not instance) named however you like such that:

        class Acct:
            balance = YourDescriptor()
        a = Acct(); a.balance = 10  -> ok, a.balance == 10
        a.balance = -1              -> raises ValueError
        Acct.balance                -> the descriptor object itself

    Values must be stored per instance (two Acct objects must not share).
    Use __set_name__ so the descriptor works for any attribute name.
    """
    todo()


def ex_make_readonly_after_set():
    """
    Return a descriptor CLASS implementing write-once semantics: the first
    assignment stores the value; any later assignment raises AttributeError.
    Reading before any assignment raises AttributeError too.
    """
    todo()


def ex_make_logged_method():
    """
    Return a descriptor CLASS that wraps a function like a decorator:

        class Svc:
            @YourDescriptor
            def ping(self, x): return x * 2
        s = Svc(); s.ping(3) -> 6 and s.calls == ['ping']

    __get__ must return a callable bound to the instance that appends the
    method name to instance.calls (create the list if missing) and then
    calls the original function with (instance, *args). Hint: store the
    function in __init__, capture the name in __set_name__.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _positive_checks():
    D = ex_make_positive_descriptor()

    class Acct:
        balance = D()

    a, b = Acct(), Acct()
    a.balance, b.balance = 10, 20
    try:
        a.balance = -1
        rejected = False
    except ValueError:
        rejected = True
    return a.balance, b.balance, rejected, isinstance(Acct.balance, D)


def _write_once_checks():
    D = ex_make_readonly_after_set()

    class Cfg:
        token = D()

    c = Cfg()
    try:
        c.token
        early = False
    except AttributeError:
        early = True
    c.token = "abc"
    try:
        c.token = "xyz"
        second = False
    except AttributeError:
        second = True
    return early, c.token, second


def _logged_checks():
    D = ex_make_logged_method()

    class Svc:
        @D
        def ping(self, x):
            return x * 2

        @D
        def pong(self):
            return "pong"

    s = Svc()
    return s.ping(3), s.pong(), s.calls


check("positive descriptor", _positive_checks, (10, 20, True, True))
check("write-once descriptor", _write_once_checks, (True, "abc", True))
check("logged method descriptor", _logged_checks, (6, "pong", ["ping", "pong"]))

summary()
