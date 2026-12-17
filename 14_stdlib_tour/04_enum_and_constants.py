"""
enum: named constants that can't be misspelled

String constants like STATUS = "running" work until someone types "runing".
Enums give each constant an identity, a name, a value, and a home. This
lesson covers Enum, auto, IntEnum, StrEnum (3.11), Flag, iteration and
lookup, @unique, and when an enum beats a plain string. You should know
classes basics (Chapter 09).
Why it matters: state machines, log levels, permissions and config keys all
want a closed set of values — exactly what an enum is.
"""

from enum import Enum, Flag, IntEnum, StrEnum, auto, unique

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. A basic Enum
# ===========================================================================
section("1. A basic Enum")

class Status(Enum):
    STOPPED = 0
    STARTING = 1
    RUNNING = 2
    FAILED = 3

demo("Status.RUNNING")                  # members print as Class.NAME
demo("Status.RUNNING.name")
demo("Status.RUNNING.value")
demo("type(Status.RUNNING)")
demo("Status.RUNNING is Status.RUNNING")        # members are singletons
demo("Status.RUNNING == 2")             # a plain Enum is NOT its value
demo("Status(2)")                       # lookup BY VALUE
demo("Status['FAILED']")                # lookup BY NAME
demo("Status(99)")                      # ValueError
demo("Status['RUNING']")                # KeyError: the typo is caught, loudly
demo("list(Status)")                    # iteration, in definition order
demo("len(Status)")
demo("Status.RUNNING in Status")

# ===========================================================================
# 2. auto(), aliases and @unique
# ===========================================================================
section("2. auto(), aliases and @unique")

# auto() hands out 1, 2, 3... so you don't maintain numbers by hand.
class Level(Enum):
    LOW = auto()
    MID = auto()
    HIGH = auto()
    MEDIUM = 2                          # same value as MID -> this is an ALIAS

demo("[m.value for m in Level]")        # aliases are skipped when iterating
demo("Level.MEDIUM is Level.MID")
demo("Level.__members__['MEDIUM']")     # but __members__ shows them

# @unique forbids aliases — handy when a duplicate would be a bug.
try:
    @unique
    class Bad(Enum):
        A = 1
        B = 1
except ValueError as exc:
    print(f"  @unique refused the class: {exc}")

# ===========================================================================
# 3. IntEnum and StrEnum: enums that also act like their value
# ===========================================================================
section("3. IntEnum and StrEnum: enums that also act like their value")

class Priority(IntEnum):                # compares and sorts like an int
    LOW = 1
    HIGH = 10

demo("Priority.HIGH > Priority.LOW")
demo("Priority.HIGH == 10")
demo("sorted([Priority.HIGH, Priority.LOW])")
demo("Priority.HIGH + 1")               # arithmetic gives a plain int back

class Color(StrEnum):                   # 3.11+: members ARE strings
    RED = "red"
    GREEN = auto()                      # auto() on StrEnum = lowercase name

demo("Color.GREEN.value")
demo("Color.RED == 'red'")
demo("f'{Color.RED}'")                  # formats as the bare string
demo("f'{Status.RUNNING}'")             # plain Enum formats as Class.NAME
demo("Color.RED.upper()")               # str methods work
note("StrEnum/IntEnum are perfect for values that get serialised (JSON, DB, argv).")

# ===========================================================================
# 4. Flag: combinable bit flags
# ===========================================================================
section("4. Flag: combinable bit flags")

class Perm(Flag):
    READ = auto()                       # 1
    WRITE = auto()                      # 2
    EXEC = auto()                       # 4

rw = Perm.READ | Perm.WRITE
demo("rw")
demo("rw.value")
demo("Perm.READ in rw")
demo("Perm.EXEC in rw")
demo("rw & Perm.WRITE")
demo("rw ^ Perm.READ")
demo("Perm(0)")                         # the empty flag is falsy
demo("bool(Perm(0))")
demo("list(rw)")                        # 3.11+: iterate the set bits
demo("Perm(7)")                         # value -> combined member

# ===========================================================================
# 5. Enums with behaviour, and lookups in practice
# ===========================================================================
section("5. Enums with behaviour, and lookups in practice")

class Unit(Enum):
    CELSIUS = "C"
    FAHRENHEIT = "F"

    def convert(self, value: float) -> float:
        """Convert `value` from this unit to the other one."""
        if self is Unit.CELSIUS:
            return value * 9 / 5 + 32
        return (value - 32) * 5 / 9

demo("Unit.CELSIUS.convert(100)")
demo("Unit('F').convert(212)")

# Safe lookup when input might be garbage: build a dict or catch ValueError.
def parse_status(raw: str) -> Status:
    try:
        return Status[raw.upper()]
    except KeyError:
        return Status.FAILED

demo("parse_status('running')")
demo("parse_status('garbage')")

# Enums shine in match statements (3.10+): the names are checked at import.
def describe(s: Status) -> str:
    match s:
        case Status.RUNNING:
            return "all good"
        case Status.STOPPED | Status.FAILED:
            return "needs attention"
        case _:
            return "wait"

demo("describe(Status.FAILED)")
note("Why not strings? 1) typos fail loudly at import, not silently at 3am;",
     "2) IDEs autocomplete members; 3) the set of values is closed and iterable;",
     "4) members can carry methods and extra data.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

class Weekday(Enum):
    MON = 1
    TUE = 2
    WED = 3
    THU = 4
    FRI = 5
    SAT = 6
    SUN = 7


def ex_status_name(code: int) -> str:
    """
    Return the NAME of the Status member with value `code`, or 'UNKNOWN' if
    no member has that value. ex_status_name(2) -> 'RUNNING'; ex_status_name(42) -> 'UNKNOWN'
    """
    todo()


def ex_next_weekday(day: Weekday) -> Weekday:
    """
    Return the day after `day`, wrapping SUN -> MON. Use the member's value
    and look up by value; don't write a 7-way if.
    ex_next_weekday(Weekday.FRI) -> Weekday.SAT; ex_next_weekday(Weekday.SUN) -> Weekday.MON
    """
    todo()


def ex_permissions(names: list) -> Perm:
    """
    Combine permission names (case-insensitive) into one Perm flag.
    ex_permissions(["read", "WRITE"]) -> Perm.READ|Perm.WRITE
    ex_permissions([]) -> Perm(0)
    """
    todo()


def ex_make_enum(name: str, members: list):
    """
    Build and return a NEW Enum class called `name` whose members are the
    given strings with values 1, 2, 3... (hint: the functional API
    Enum(name, members) does exactly this).
    ex_make_enum("Host", ["storage_01", "gateway_01"]) -> an Enum with Host.storage_01.value == 1
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("status_name", ex_status_name, "RUNNING", 2)
check("status_name unknown", ex_status_name, "UNKNOWN", 42)
check("next_weekday", ex_next_weekday, Weekday.SAT, Weekday.FRI)
check("next_weekday wraps", ex_next_weekday, Weekday.MON, Weekday.SUN)
check("permissions", ex_permissions, Perm.READ | Perm.WRITE, ["read", "WRITE"])
check("permissions empty", ex_permissions, Perm(0), [])
check("make_enum names", lambda: [m.name for m in ex_make_enum("Host", ["storage_01", "gateway_01"])], ["storage_01", "gateway_01"])
check("make_enum values", lambda: ex_make_enum("Host", ["storage_01", "gateway_01"])["gateway_01"].value, 2)

summary()
