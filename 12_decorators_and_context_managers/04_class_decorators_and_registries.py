"""
Class decorators: registries, added methods, dataclass

`@something` above a `class` statement works exactly like it does above a
`def`: the class object is passed in and whatever comes back is bound to
the name. You should know classes (Chapter 09) and lessons 01-03. In real
code class decorators power plugin registries, ORMs, serialisers and
`@dataclass` itself — all without a metaclass.
"""

import dataclasses
from dataclasses import dataclass

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. A class decorator receives the class, returns a class
# ===========================================================================
section("1. A class decorator receives the class, returns a class")

# Adding a __repr__ built from the instance's attributes. The decorator
# MUTATES the class (setattr) and returns the SAME class object.
def auto_repr(cls):
    def __repr__(self):
        fields = ", ".join(f"{k}={v!r}" for k, v in vars(self).items())
        return f"{type(self).__name__}({fields})"
    cls.__repr__ = __repr__
    return cls

@auto_repr
class Sensor:
    def __init__(self, name, value):
        self.name = name
        self.value = value

demo("Sensor('cpu', 71.5)")
# `@auto_repr class Sensor` == `Sensor = auto_repr(Sensor)`. Same as functions.

# ===========================================================================
# 2. A plugin registry
# ===========================================================================
section("2. A plugin registry")

# The decorator stores the class in a dict and returns it UNCHANGED. The
# `@` line becomes a one-word way of saying "this class is a plugin".
PLUGINS: dict[str, type] = {}

def plugin(cls):
    PLUGINS[cls.__name__.lower()] = cls
    return cls

@plugin
class Ping:
    def run(self, host): return f"ping {host}"

@plugin
class Reboot:
    def run(self, host): return f"reboot {host}"

demo("sorted(PLUGINS)")
demo("PLUGINS['ping']().run('storage-01')")

# Dispatch by name, e.g. from a CLI argument or a config file:
def run_plugin(name, host):
    cls = PLUGINS.get(name)
    return cls().run(host) if cls else f"no plugin {name!r}"

demo("run_plugin('reboot', 'gateway-01')")
demo("run_plugin('dance', 'gateway-01')")
# With arguments (@plugin_named("status")) it's the factory pattern of lesson 03.

# ===========================================================================
# 3. Memoising instances (a singleton / flyweight)
# ===========================================================================
section("3. Memoising instances (a singleton / flyweight)")

# Return the same instance for the same constructor arguments. Replacing
# the class with a FUNCTION is the simplest way ...
def memoised(cls):
    instances = {}
    def get_instance(*args):
        if args not in instances:
            instances[args] = cls(*args)
        return instances[args]
    get_instance.instances = instances
    return get_instance

@memoised
class Connection:
    def __init__(self, host):
        self.host = host

demo("Connection('storage-01') is Connection('storage-01')")
demo("len(Connection.instances)")

# ... but the name `Connection` is now a function, so these break:
demo("type(Connection).__name__")
demo("isinstance(Connection('storage-01'), Connection)")   # TypeError: not a class
note("To keep a real class, override cls.__new__ or use a metaclass (Ch 17).",
     "For most code, functools.cache on a factory FUNCTION is simpler still.")

# ===========================================================================
# 4. @dataclass is 'just' a class decorator
# ===========================================================================
section("4. @dataclass is 'just' a class decorator")

# dataclass reads the class's annotations and WRITES methods onto it.
demo("callable(dataclass)")
demo("type(dataclass).__name__")

class Plain:
    name: str
    port: int = 22

demo("'__init__' in vars(Plain)")           # no generated __init__ yet
Host = dataclass(Plain)                     # apply it by hand -- same as @dataclass
demo("Host is Plain")                        # it mutated and returned the same class
demo("'__init__' in vars(Host), '__eq__' in vars(Host)")
demo("Host('storage-01', 2049)")
demo("[f.name for f in dataclasses.fields(Host)]")
note("Being a plain function, you can write your own that reads __annotations__.")

# ===========================================================================
# 5. Adding methods to a class dynamically
# ===========================================================================
section("5. Adding methods to a class dynamically")

# setattr on a class adds a method visible to all instances, existing or
# future. Functions become methods because of the descriptor protocol.
def describe(self):
    return f"{type(self).__name__} {self.name}"

setattr(Sensor, "describe", describe)
s = Sensor("gpu", 48.0)
demo("s.describe()")

# A decorator that installs the decorated function onto a given class:
def add_method(cls):
    def decorator(fn):
        setattr(cls, fn.__name__, fn)
        return fn                               # keep the standalone function usable too
    return decorator

@add_method(Sensor)
def hot(self, limit=70):
    return self.value > limit

demo("Sensor('cpu', 71.5).hot()")
note("This is 'monkey patching'. Fine for tests and plugins, confusing in",
     "production code -- readers can't see the method in the class body.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_add_str(cls):
    """
    Class decorator: add a __str__ that returns "ClassName: k=v, k=v" built
    from vars(self) in insertion order, and return the SAME class.
    @ex_add_str class P: def __init__(self): self.x = 1   -> str(P()) == "P: x=1"
    """
    todo()


def ex_make_registry():
    """
    Return a tuple (registry, register) where registry is an empty dict and
    register is a class decorator that stores the class under its lower-cased
    name and returns the class unchanged.
    reg, register = ex_make_registry(); @register class Ping: ...
    -> reg == {"ping": Ping}
    """
    todo()


def ex_with_tag(tag: str):
    """
    Class decorator FACTORY: ex_with_tag("net") sets a class attribute
    `tag = "net"` on the decorated class and returns the class.
    """
    todo()


def ex_singleton(cls):
    """
    Class decorator: every call to the decorated name returns the SAME
    instance (created on first call, with the first call's arguments).
    Returning a function instead of the class is acceptable here.
    S = ex_singleton(C); S(1) is S(2) -> True.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _add_str_ok():
    @ex_add_str
    class P:
        def __init__(self):
            self.x = 1
            self.name = "storage-01"
    return str(P()) == "P: x=1, name='storage-01'" and P.__name__ == "P"


def _registry_ok():
    reg, register = ex_make_registry()

    @register
    class Ping:
        pass
    return reg == {"ping": Ping} and register(Ping) is Ping


def _tag_ok():
    @ex_with_tag("net")
    class A:
        pass
    return A.tag == "net" and A.__name__ == "A"


def _singleton_ok():
    class C:
        def __init__(self, n):
            self.n = n
    S = ex_singleton(C)
    a, b = S(1), S(2)
    return a is b and a.n == 1


check("add_str builds from vars", _add_str_ok, True)
check("make_registry stores classes", _registry_ok, True)
check("with_tag sets attribute", _tag_ok, True)
check("singleton returns one instance", _singleton_ok, True)

summary()
