"""
Dynamic classes: type(), __init_subclass__, metaclasses

A `class` statement is sugar for a call to `type(name, bases, namespace)`.
Once you see that, you can build classes from config, register subclasses
automatically, and (rarely) customise class creation with a metaclass.
You should know chapter 09 and lessons 01-03. Why it matters: enum,
dataclasses, abc, Django models and pydantic all hook class creation; and
you will be asked in interviews what a metaclass is. The honest answer is
"__init_subclass__ usually, a metaclass almost never".
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. class statements are type() calls
# ===========================================================================
section("1. class statements are type() calls")

# These two are equivalent. The class body runs as a function whose locals
# become the namespace dict; then type() turns that dict into a class.
class Host:
    role = "generic"

    def ping(self):
        return f"{self.name}: pong"


def ping(self):
    return f"{self.name}: pong"

Host2 = type("Host2", (object,), {"role": "generic", "ping": ping})

demo("type(Host) is type(Host2) is type")
demo("Host2.__name__, Host2.__mro__")
h = Host2()
h.name = "storage-01"
demo("h.ping()")

# Build classes from data. This is how namedtuple / enum factories work.
def make_record(name, fields):
    def __init__(self, *values):
        for f, v in zip(fields, values, strict=True):
            setattr(self, f, v)
    def __repr__(self):
        return f"{name}(" + ", ".join(f"{f}={getattr(self, f)!r}" for f in fields) + ")"
    return type(name, (), {"__init__": __init__, "__repr__": __repr__, "fields": fields})

Sensor = make_record("Sensor", ["id", "celsius"])
demo("Sensor('cpu', 61.5)")
demo("Sensor.fields")
demo("Sensor('cpu')")                              # strict zip -> ValueError
note("type(x) with one argument asks for the type; type(n, b, d) with three",
     "builds a class. Same callable, two jobs (an old wart, but useful).")

# ===========================================================================
# 2. __init_subclass__: the 90% metaclass replacement (3.6+)
# ===========================================================================
section("2. __init_subclass__: the 90% metaclass replacement (3.6+)")


class Plugin:
    registry: dict[str, type] = {}

    # Runs on the BASE class every time a subclass is created. Keyword
    # arguments in the class statement are delivered here.
    def __init_subclass__(cls, *, command=None, **kwargs):
        super().__init_subclass__(**kwargs)
        cls.command = command or cls.__name__.lower()
        Plugin.registry[cls.command] = cls


class Backup(Plugin):
    pass

class Restart(Plugin, command="reboot"):
    pass


demo("sorted(Plugin.registry)")
demo("Plugin.registry['reboot'] is Restart")
demo("Backup.command")
note("Auto-registration, enforcing required attributes, injecting helpers:",
     "all doable here with zero metaclass. Reach for this first.")


class Needs:
    def __init_subclass__(cls, **kw):
        super().__init_subclass__(**kw)
        if "run" not in cls.__dict__:
            raise TypeError(f"{cls.__name__} must define run()")

demo("type('Bad', (Needs,), {})")                   # fails at class-creation time
demo("type('Good', (Needs,), {'run': lambda self: 1}).__name__")

# ===========================================================================
# 3. __class_getitem__: what makes list[int] work
# ===========================================================================
section("3. __class_getitem__: what makes list[int] work")


class Matrix:
    def __class_getitem__(cls, item):               # 3.7+; used by typing generics
        return f"{cls.__name__}[{item!r}]"

demo("Matrix[int]")
demo("Matrix[3, 4]")
demo("list[int]")                                  # builtins do this too (types.GenericAlias)
demo("type(list[int]).__name__")
note("typing.Generic gives you this for free; define it yourself only for",
     "non-typing uses like Matrix[rows, cols] shapes.")

# ===========================================================================
# 4. A real metaclass: __new__ and __call__
# ===========================================================================
section("4. A real metaclass: __new__ and __call__")

# A metaclass is the type of a type. `type` is the default. Subclass it and
# override __new__ (how the class object is built) or __call__ (what happens
# when you call the class to make an instance).


class Meta(type):
    def __new__(mcls, name, bases, ns, **kw):
        ns["created_by"] = "Meta"                   # inject attributes
        ns["slots_used"] = [k for k in ns if not k.startswith("__")]
        cls = super().__new__(mcls, name, bases, ns)
        return cls

    def __call__(cls, *args, **kwargs):             # cls is the class being instantiated
        print(f"      Meta.__call__ building a {cls.__name__}")
        return super().__call__(*args, **kwargs)    # -> cls.__new__ + cls.__init__


class Service(metaclass=Meta):
    port = 80

    def __init__(self, name):
        self.name = name


demo("type(Service)")
demo("Service.created_by, Service.slots_used")
s = Service("web")
demo("s.name")


# The classic: a Singleton metaclass caches the first instance per class.
class Singleton(type):
    _instances: dict = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super().__call__(*args, **kwargs)
        return cls._instances[cls]


class Settings(metaclass=Singleton):
    def __init__(self):
        self.theme = "dark"

demo("Settings() is Settings()")
Settings().theme = "light"
demo("Settings().theme")
note("Metaclass __call__ can do what __init_subclass__ cannot: intercept",
     "INSTANCE creation. That is the genuinely unique power.")

# ===========================================================================
# 5. __prepare__ and where it is used
# ===========================================================================
section("5. __prepare__ and where it is used")


class Ordered(type):
    @classmethod
    def __prepare__(mcls, name, bases, **kw):        # returns the namespace to fill
        print("      __prepare__ handing out the namespace dict")
        return {"_prepared": True}


class Q(metaclass=Ordered):
    a = 1

demo("Q._prepared")
note("Before 3.6 __prepare__ returned an OrderedDict so fields kept order.",
     "Dicts are ordered now, so __prepare__ is rare; enum uses it to catch",
     "duplicate member names at definition time.")

# ===========================================================================
# 6. When NOT to use a metaclass
# ===========================================================================
section("6. When NOT to use a metaclass")

note("Don't, if: __init_subclass__, a class decorator, or a descriptor works.",
     "Don't, if: two libraries' metaclasses would clash (TypeError: metaclass",
     "  conflict) — a user can only inherit one metaclass lineage.",
     "Don't, if: readers of your code need to debug it at 2am.",
     "Do, if: you must control instance creation (Singleton), or you are",
     "  writing a framework where the class statement IS the DSL (enum, ORM).")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_make_class(name: str, **attrs) -> type:
    """
    Build and return a class called `name` with the given class attributes,
    plus an attribute `fields` = sorted list of attr names, using type()
    (no `class` statement). C = ex_make_class('Pt', x=1, y=2);
    C.__name__ -> 'Pt'; C.x -> 1; C.fields -> ['x', 'y']; C().y -> 2.
    """
    todo()


def ex_plugin_base() -> type:
    """
    Return a base class with a class attribute `registry` (dict) such that
    every subclass is registered under a key: the `kind=` class keyword if
    given, else the subclass name lowercased.

        Base = ex_plugin_base()
        class Nginx(Base): ...            -> Base.registry['nginx'] is Nginx
        class Pg(Base, kind='db'): ...    -> Base.registry['db'] is Pg

    Use __init_subclass__, not a metaclass.
    """
    todo()


def ex_singleton_meta() -> type:
    """
    Return a METACLASS implementing per-class singletons: for any class C
    using it, C() is C(), and two different classes keep separate instances.
    Also give it a classmethod-like behaviour: C.reset() forgets the cached
    instance so the next C() builds a fresh one. Hint: methods defined on a
    metaclass are callable on the class (C.reset()) but not on instances.
    """
    todo()


def ex_require_methods(*names) -> type:
    """
    Return a METACLASS that raises TypeError when a class is created without
    defining ALL of `names` somewhere in its MRO (the first class using the
    metaclass directly, i.e. the base, is exempt).

        M = ex_require_methods('start', 'stop')
        class Base(metaclass=M): ...                     # ok, exempt
        class Svc(Base): def start(self)...; def stop(self)...   # ok
        class Half(Base): def start(self)...             # TypeError

    Hint: in Meta.__new__, build the class with super().__new__, then check
    `any(name in vars(k) for k in cls.__mro__[:-1])` unless bases == ().
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _make_class_checks():
    C = ex_make_class("Pt", x=1, y=2)
    return C.__name__, C.x, C.fields, C().y, type(C) is type


def _plugin_checks():
    Base = ex_plugin_base()

    class Nginx(Base):
        pass

    class Pg(Base, kind="db"):
        pass

    return sorted(Base.registry), Base.registry["db"] is Pg


def _singleton_checks():
    M = ex_singleton_meta()

    class A(metaclass=M):
        pass

    class B(metaclass=M):
        pass

    a1, a2, b1 = A(), A(), B()
    A.reset()
    a3 = A()
    return a1 is a2, a1 is b1, a3 is a1


def _require_checks():
    M = ex_require_methods("start", "stop")

    class Base(metaclass=M):
        pass

    class Svc(Base):
        def start(self): ...
        def stop(self): ...

    try:
        class Half(Base):
            def start(self): ...
        raised = False
    except TypeError:
        raised = True
    return Svc.__name__, raised


check("make_class", _make_class_checks, ("Pt", 1, ["x", "y"], 2, True))
check("plugin_base", _plugin_checks, (["db", "nginx"], True))
check("singleton_meta", _singleton_checks, (True, False, False))
check("require_methods", _require_checks, ("Svc", True))

summary()
