"""
Attribute access hooks: __getattr__, __setattr__ and friends

Every dot in `obj.name` is a method call you can intercept. Python offers
two read hooks (one for misses, one for everything), a write hook, a delete
hook, and a hook for dir(). With them you build proxies, lazy attributes,
attribute-style dicts and ORMs. You should know chapter 09 and lesson 01 of
this chapter. Why it matters: unittest.mock, SQLAlchemy models, requests'
Response, and many config libraries are built on exactly these hooks.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. __getattr__ runs only on a MISS
# ===========================================================================
section("1. __getattr__ runs only on a MISS")


class Config:
    def __init__(self):
        self.debug = False

    # Called only when normal lookup (instance dict, class, bases) failed.
    def __getattr__(self, name):
        if name.startswith("default_"):
            return None
        raise AttributeError(f"{type(self).__name__} has no {name!r}")


cfg = Config()
demo("cfg.debug")                     # found normally -> __getattr__ NOT called
demo("cfg.default_port")              # missing -> __getattr__ -> None
demo("cfg.port")                      # missing -> our AttributeError
demo("getattr(cfg, 'port', 8080)")    # getattr's default needs AttributeError...
note("...so always raise AttributeError (not KeyError) from __getattr__;",
     "hasattr() and getattr(default) rely on that exact exception type.")

# ===========================================================================
# 2. __getattribute__ runs on EVERY access (recursion trap)
# ===========================================================================
section("2. __getattribute__ runs on EVERY access (recursion trap)")


class Loud:
    def __init__(self):
        self.x = 1

    def __getattribute__(self, name):
        # DON'T write self.__dict__[name] here: that is attribute access too
        # and calls __getattribute__ again -> RecursionError.
        print(f"      (looking up {name})")
        return object.__getattribute__(self, name)   # delegate to the base


loud = Loud()
demo("loud.x")
demo("loud.__dict__")                 # even this goes through the hook


class Broken:
    def __getattribute__(self, name):
        return self.__dict__[name]    # infinite recursion


demo("Broken().anything")
note("Rule: inside __getattribute__ / __setattr__ always call the",
     "object.* version (or super()). You almost never need __getattribute__;",
     "__getattr__ covers 95% of cases and has no recursion trap.")

# ===========================================================================
# 3. __setattr__ and __delattr__
# ===========================================================================
section("3. __setattr__ and __delattr__")


class Frozen:
    def __init__(self, **fields):
        # self.x = ... would call our __setattr__ and be refused, so we
        # write into __dict__ via object.__setattr__ (the escape hatch).
        for k, v in fields.items():
            object.__setattr__(self, k, v)

    def __setattr__(self, name, value):
        raise AttributeError(f"{type(self).__name__} is frozen; cannot set {name}")

    def __delattr__(self, name):
        raise AttributeError(f"{type(self).__name__} is frozen; cannot delete {name}")


host = Frozen(name="storage-01", ip="10.20.1.5")
demo("host.name")
demo("setattr(host, 'name', 'other')")   # same as  host.name = 'other'
demo("delattr(host, 'ip')")              # same as  del host.ip
demo("vars(host)")
note("dataclasses(frozen=True) does exactly this. Note setattr via",
     "object.__setattr__ still works: 'frozen' is a convention, not a lock.")

# ===========================================================================
# 4. AttrDict: attribute-style access to a dict
# ===========================================================================
section("4. AttrDict: attribute-style access to a dict")


class AttrDict(dict):
    """d.key reads/writes d['key']. Handy for config; risky for arbitrary keys."""

    def __getattr__(self, name):
        try:
            return self[name]
        except KeyError:
            raise AttributeError(name) from None

    def __setattr__(self, name, value):
        self[name] = value

    def __delattr__(self, name):
        del self[name]


d = AttrDict(host="gateway-01", port=8123)
demo("d.host")
d.port = 8443
demo("d['port']")
demo("d.keys")                        # dict methods win: 'keys' is found normally
demo("AttrDict(keys=1).keys")         # ...so a key named 'keys' is unreachable by dot
note("That shadowing is the classic AttrDict footgun. Fine for your own",
     "config files; don't use it on data you didn't write.")

# ===========================================================================
# 5. Proxy / wrapper objects
# ===========================================================================
section("5. Proxy / wrapper objects")


class LoggingProxy:
    """Forward everything to a wrapped object and log method calls."""

    def __init__(self, target):
        object.__setattr__(self, "_target", target)
        object.__setattr__(self, "calls", [])

    def __getattr__(self, name):              # only misses reach here ...
        attr = getattr(self._target, name)    # ... so _target/calls resolve normally
        if callable(attr):
            def wrapper(*a, **kw):
                self.calls.append(name)
                return attr(*a, **kw)
            return wrapper
        return attr

    def __setattr__(self, name, value):
        setattr(self._target, name, value)    # writes go to the target too

    def __dir__(self):                        # make tab-completion see the target
        return sorted(set(dir(type(self))) | set(dir(self._target)))


playlist = LoggingProxy([])
playlist.append("Idioteque")
playlist.extend(["Pyramid Song", "Weird Fishes"])
demo("playlist.calls")
demo("len(playlist._target)")
demo("'append' in dir(playlist)")
demo("len(playlist)")                 # dunder lookups bypass __getattr__!
note("Special methods (len, +, ==, iteration) are looked up on the TYPE,",
     "never via __getattr__. A full proxy must define them explicitly.")

# ===========================================================================
# 6. Lazy attributes
# ===========================================================================
section("6. Lazy attributes")


class Report:
    def __init__(self, path):
        self.path = path

    def __getattr__(self, name):
        if name == "lines":
            print("      (expensive load happens once)")
            lines = [f"line {i} of {self.path}" for i in range(3)]
            self.lines = lines        # cache on the instance -> future hits miss __getattr__
            return lines
        raise AttributeError(name)


r = Report("/var/log/syslog")
demo("len(r.lines)")                  # loads
demo("len(r.lines)")                  # cached: no message this time
demo("'lines' in vars(r)")
note("Lesson 03 shows functools.cached_property, the tidy version of this.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_make_default_dict_obj(default):
    """
    Return an object such that reading ANY attribute that was never set
    returns `default`, while attributes you set normally are stored and
    returned. hasattr(obj, 'whatever') must be True.
    obj = ex_make_default_dict_obj(0); obj.hits -> 0; obj.hits = 5; obj.hits -> 5.
    """
    todo()


def ex_readonly_view(target):
    """
    Return a proxy that forwards attribute READS to target but raises
    AttributeError on any attribute WRITE or DELETE. Reads of methods must
    still work: ex_readonly_view([1]).count(1) -> 1. Setting view.x must
    raise AttributeError and target must be unchanged.
    """
    todo()


def ex_case_insensitive(**fields):
    """
    Return an object whose attributes can be read in any letter case:
    o = ex_case_insensitive(Host='storage-01'); o.host == o.HOST == o.Host == 'storage-01'.
    Unknown names raise AttributeError. Setting o.PORT = 1 then reading
    o.port -> 1. Hint: normalise names in both __getattr__ and __setattr__,
    and store the real dict with object.__setattr__ to avoid recursion.
    """
    todo()


def ex_access_counter(target):
    """
    Return a proxy around `target` with an extra attribute `counts`: a dict
    mapping attribute name -> number of times it was read through the proxy.
    p = ex_access_counter("abc"); p.upper(); p.upper(); p.lower()
    p.counts -> {'upper': 2, 'lower': 1}. Reading p.counts itself must not
    be counted. Hint: __getattr__ only sees misses, so make counts a real
    instance attribute.
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _default_obj_checks():
    o = ex_make_default_dict_obj(0)
    before = o.hits
    o.hits = 5
    return before, o.hits, hasattr(o, "anything")


def _readonly_checks():
    target = [1, 2, 1]
    view = ex_readonly_view(target)
    n = view.count(1)
    try:
        view.x = 1
        blocked = False
    except AttributeError:
        blocked = True
    return n, blocked, hasattr(target, "x")


def _case_checks():
    o = ex_case_insensitive(Host="storage-01")
    o.PORT = 1
    return o.host, o.HOST, o.port, hasattr(o, "nope")


def _counter_checks():
    p = ex_access_counter("abc")
    p.upper(); p.upper(); p.lower()
    _ = p.counts
    return p.counts


check("default_dict_obj", _default_obj_checks, (0, 5, True))
check("readonly_view", _readonly_checks, (2, True, False))
check("case_insensitive", _case_checks, ("storage-01", "storage-01", 1, False))
check("access_counter", _counter_checks, {"upper": 2, "lower": 1})

summary()
