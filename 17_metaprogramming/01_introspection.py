"""
Introspection: asking objects about themselves

Python objects carry their own metadata and you can read it at runtime:
what type is this, which attributes does it have, what parameters does that
function take, which line of which file defined it. This is the foundation
for every tool you use daily (debuggers, test runners, dataclasses, pytest
fixtures, the toolkit.demo() helper in this course). You should know
chapter 09 (classes) and chapter 04 (functions) first.
"""

import inspect
import sys

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. type / isinstance / issubclass
# ===========================================================================
section("1. type / isinstance / issubclass")


class Sensor:
    unit = "C"

    def __init__(self, name, reading):
        self.name = name
        self.reading = reading

    def describe(self):
        return f"{self.name}={self.reading}{self.unit}"


class Thermistor(Sensor):
    pass


t = Thermistor("cpu", 61.5)
demo("type(t)")
demo("type(t) is Thermistor")
demo("type(t) is Sensor")             # type() is exact ...
demo("isinstance(t, Sensor)")         # ... isinstance() respects inheritance
demo("issubclass(Thermistor, Sensor)")
demo("isinstance(t, (int, Sensor))")  # a tuple means "any of these"
note("Prefer isinstance() over type(x) == T; subclasses should still count.")

# ===========================================================================
# 2. hasattr / getattr / setattr / delattr
# ===========================================================================
section("2. hasattr / getattr / setattr / delattr")

# These four let you use attribute names that are only known at runtime
# (strings), which is what config loaders and serialisers do all day.
demo("hasattr(t, 'reading')")
demo("getattr(t, 'reading')")
demo("getattr(t, 'missing', 'n/a')")  # third arg = default instead of AttributeError
demo("getattr(t, 'missing')")
setattr(t, "location", "rack-1")      # same as  t.location = 'rack-1'
demo("t.location")
delattr(t, "location")                # same as  del t.location
demo("hasattr(t, 'location')")

field = "reading"
demo("getattr(t, field) * 2")         # dynamic name -> this is why getattr exists

# ===========================================================================
# 3. vars / __dict__ / dir
# ===========================================================================
section("3. vars / __dict__ / dir")

# Instance attributes live in a plain dict: obj.__dict__. vars(obj) returns it.
demo("vars(t)")
demo("t.__dict__ is vars(t)")
# Class attributes live on the class (a mappingproxy = read-only view).
demo("'unit' in vars(Sensor)")
demo("'unit' in vars(t)")             # not on the instance! found via the class
demo("type(vars(Sensor)).__name__")
# dir() merges instance + class + bases and sorts. It is for humans.
demo("[n for n in dir(t) if not n.startswith('_')]")
note("Lookup order for t.unit: t.__dict__, then Thermistor.__dict__, then",
     "Sensor.__dict__ ... (the MRO). Lesson 03 adds descriptors to this.")

# ===========================================================================
# 4. The inspect module
# ===========================================================================
section("4. The inspect module")

def alert(host: str, level: int = 1, *tags, quiet=False, **extra) -> str:
    """Build an alert line."""
    return f"[{level}] {host}"

sig = inspect.signature(alert)
demo("str(sig)")
demo("list(sig.parameters)")
demo("sig.parameters['level'].default")
demo("sig.parameters['tags'].kind.name")
demo("sig.return_annotation")
# bind() checks a call *without* calling. Great for validating config.
demo("sig.bind('storage-01', 2).arguments")
demo("sig.bind()")                    # missing required arg -> TypeError

demo("inspect.isfunction(alert)")
demo("inspect.isclass(Sensor)")
demo("inspect.ismethod(t.describe)")
demo("inspect.getdoc(alert)")
demo("inspect.getsource(alert).splitlines()[0]")
demo("inspect.getsourcefile(alert).rsplit('/', 1)[-1]")
# getmembers(obj, predicate) -> sorted (name, value) pairs. Filter with the is* helpers.
demo("[n for n, _ in inspect.getmembers(Sensor, inspect.isfunction)]")
note("getsource() needs the .py file on disk; it fails for C functions,",
     "lambdas typed in the REPL, and exec()'d code.")

# ===========================================================================
# 5. Frames: how toolkit.demo() works
# ===========================================================================
section("5. Frames: how toolkit.demo() works")

# Every running function has a *frame* object: its locals, globals, and the
# line being executed. sys._getframe(0) is the current frame, (1) the caller.
def who_called_me():
    caller = sys._getframe(1)
    return caller.f_code.co_name, caller.f_lineno

def outer():
    return who_called_me()

demo("outer()")                       # the caller is outer, at outer's line
demo("who_called_me()")               # via demo(): the caller is eval's own
                                      # frame, named '<module>', line 1 of the string
# demo() itself does exactly this: it grabs the caller's frame and passes
# f_globals / f_locals to eval() so your variables are visible. Open
# toolkit.py and read demo() now — it is 10 lines and no longer magic.
secret = "visible to demo via f_globals"
demo("secret")
demo("inspect.currentframe().f_code.co_name")
demo("inspect.stack()[0].function")   # inspect.stack() is the friendly wrapper
note("The underscore in _getframe means 'CPython detail, not guaranteed'.",
     "Debuggers, loggers (logging's %(lineno)s) and pytest all use it anyway.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_public_methods(obj) -> list[str]:
    """
    Return the sorted names of the *callable* attributes of obj that do not
    start with an underscore. ex_public_methods(Sensor("x", 1)) -> ['describe']
    (unit is not callable, so it is excluded). Use dir() + getattr + callable.
    """
    todo()


def ex_required_params(fn) -> list[str]:
    """
    Return the names of fn's parameters that have NO default value and are
    not *args / **kwargs, in declaration order.
    ex_required_params(alert) -> ['host']. ex_required_params(len) may raise;
    only functions written in Python need to work. Hint: inspect.signature,
    Parameter.empty, Parameter.VAR_POSITIONAL / VAR_KEYWORD.
    """
    todo()


def ex_caller_name() -> str:
    """
    Return the name of the function that called ex_caller_name(). When the
    check below calls it through a helper named `via_helper`, the answer is
    'via_helper'. Hint: sys._getframe(1).f_code.co_name.
    """
    todo()


def ex_to_dict(obj, *, include_class_attrs: bool = False) -> dict:
    """
    Return a dict of obj's attributes. By default only instance attributes
    (vars(obj)). If include_class_attrs=True, also add non-callable,
    non-dunder attributes found on type(obj) and its bases that the instance
    does not override. ex_to_dict(Sensor("cpu", 61.5)) ->
    {'name': 'cpu', 'reading': 61.5}; with include_class_attrs=True also
    'unit': 'C'. Hint: inspect.getmro(type(obj)) and vars(cls).
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def via_helper():
    return ex_caller_name()


check("public_methods", ex_public_methods, ["describe"], Sensor("x", 1))
check("public_methods: str has many", ex_public_methods,
      lambda r: "upper" in r and "__len__" not in r, "abc")
check("required_params", ex_required_params, ["host"], alert)
check("required_params: none", ex_required_params, [], lambda a=1, b=2: 0)
check("caller_name", via_helper, "via_helper")
check("to_dict: instance only", ex_to_dict, {"name": "cpu", "reading": 61.5},
      Sensor("cpu", 61.5))
check("to_dict: with class attrs", ex_to_dict,
      {"name": "cpu", "reading": 61.5, "unit": "C"},
      Thermistor("cpu", 61.5), include_class_attrs=True)

summary()
