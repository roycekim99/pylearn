"""
Formatting: f-strings in depth, and the older styles

f-strings are how modern Python turns values into text. This lesson goes
deep on the *format spec mini-language* (width, alignment, fill, sign,
thousands separators, precision, type codes), the !r/!s conversions, the
`=` debug specifier, nested specs and datetime formatting. Then it shows
str.format() and %-formatting so you can read code written before 2016,
string.Template for user-supplied templates, and a peek at 3.14 t-strings.
You should know basic f"{x}" already (chapter 01).

Why it matters: every CLI table, log line and report you write is formatting.
"""

from datetime import datetime
from string import Template

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Expressions, conversions and the = specifier
# ===========================================================================
section("1. Expressions, conversions and the = specifier")

host, load = "app-01", 1.8375
demo("f'{host} load {load}'")
demo("f'{host.upper()} {load * 100:.0f}%'")     # any expression; spec after the colon
demo("f'{host!r}'")             # !r -> repr(), quotes included; !s -> str() (default)
demo("f'{host=}'")              # the = specifier prints name=value — great for debugging
demo("f'{load * 2 = }'")        # spaces around = are preserved
demo("f'{host = !r:>10}'")      # = combines with conversions and specs
demo("f'{{literal braces}}'")   # double braces to print braces

# ===========================================================================
# 2. The format spec: [[fill]align][sign][0][width][,][.precision][type]
# ===========================================================================
section("2. The format spec: [[fill]align][sign][0][width][,][.precision][type]")

n = 1234567.891
demo("f'{n:,}'")                # thousands separator
demo("f'{n:_}'")                # underscore separator (also works for ints)
demo("f'{n:,.2f}'")             # separator AND two decimals
demo("f'{n:.3e}'")              # scientific
demo("f'{0.4567:.1%}'")         # percent: multiplies by 100, adds %
demo("f'{42:08.2f}'")           # zero-pad to width 8 (sign-aware)
demo("f'{42:+d} {-42:+d}'")     # always show the sign
demo("f'{42:b} {42:o} {42:x} {42:X}'")      # binary, octal, hex
demo("f'{42:#x} {42:#010b}'")   # alternate form: 0x / 0b prefix, counts in the width
demo("f'{3.14159:.3g}'")        # g: 'general' — significant digits, trims zeros
demo("f'{1/3}'")                # no spec: repr-like shortest round-trip form

# ===========================================================================
# 3. Width, alignment and fill — building tables
# ===========================================================================
section("3. Width, alignment and fill — building tables")

demo("f'[{host:>10}]'")         # right-align in 10
demo("f'[{host:<10}]'")         # left-align (default for strings)
demo("f'[{host:^10}]'")         # centre
demo("f'[{host:*^10}]'")        # fill character goes BEFORE the align char
demo("f'[{42:10}]'")            # numbers right-align by default
demo("f'[{host:.3}]'")          # precision on a string TRUNCATES it

rows = [("storage-01", 4.2, 91.0), ("gateway-01", 0.6, 44.5), ("app-01", 1.8, 12.25)]
print(f"{'host':<12} {'load':>6} {'disk%':>7}")
for name, ld, disk in rows:
    print(f"{name:<12} {ld:>6.2f} {disk:>6.1f}%")

# ===========================================================================
# 4. Nested fields: width and precision from variables
# ===========================================================================
section("4. Nested fields: width and precision from variables")

width, prec = 9, 3
demo("f'{load:{width}.{prec}f}'")      # inner braces are evaluated first
demo("f'{host:{\"<\" if len(host) < 8 else \">\"}{width}}'")
note("Nested fields let you build column widths from the data:",
     "  w = max(len(h) for h in hosts); f'{h:<{w}}'")

# ===========================================================================
# 5. Objects decide how they format: datetime and __format__
# ===========================================================================
section("5. Objects decide how they format: datetime and __format__")

when = datetime(2026, 12, 2, 9, 5, 30)
demo("f'{when}'")                       # str(when) -> ISO-ish
demo("f'{when:%Y-%m-%d}'")              # the spec is passed to datetime.__format__
demo("f'{when:%H:%M on %a %d %b}'")     # strftime codes; see the datetime docs
demo("f'{when:%Y%m%d_%H%M%S}.log'")     # a timestamped filename
note("Any class can implement __format__(self, spec) to accept its own",
     "mini-language. Chapter 09 shows how.")

# ===========================================================================
# 6. Reading old code: str.format and %-formatting
# ===========================================================================
section("6. Reading old code: str.format and %-formatting")

# str.format (2008-2016 style). Same spec language, braces filled by position
# or name. You still see it when the template is built separately from the
# values — e.g. a format string loaded from config.
demo("'{} is at {}'.format(host, '10.20.1.31')")
demo("'{1} <- {0}'.format('a', 'b')")             # explicit positions, reusable
demo("'{h:>8}|{l:.1f}'.format(h=host, l=load)")   # keywords with specs
demo("'{0[0]}.{0[1]}'.format(('storage-01', 'local'))")  # indexing inside a field
tmpl = "{name:<12} {pct:>5.1f}%"                   # a reusable template string
demo("tmpl.format(name='storage-01', pct=91)")

# %-formatting (C printf heritage). Still common in logging calls, because
# logging defers the formatting: logging.info('host %s', host).
demo("'%s is at %s' % (host, '10.20.1.31')")
demo("'%-8s|%6.2f' % (host, load)")
demo("'%(h)s has %(n)d disks' % {'h': host, 'n': 2}")
demo("'%d%%' % 91")                                # literal percent is %%
demo("'%s' % 'solo'")                              # one value: no tuple needed
demo("'%s' % ('a', 'b')")                          # TypeError: too many values
demo("'%s' % ((1, 2),)")                           # to print a tuple, wrap it in a tuple

# ===========================================================================
# 7. string.Template: safe for templates you did not write
# ===========================================================================
section("7. string.Template: safe for templates you did not write")

# f-strings evaluate ARBITRARY code, so never build one from user input.
# Template only substitutes $name placeholders — nothing can execute.
t = Template("Hello $user, $host is at ${pct}% disk")
demo("t.substitute(user='Admin', host='storage-01', pct=91)")
demo("t.substitute(user='Admin')")                 # KeyError: missing names
demo("t.safe_substitute(user='Admin')")            # leaves unknown placeholders alone
demo("Template('cost: $$5').substitute()")         # $$ is a literal dollar

# ===========================================================================
# 8. Template strings (t-strings) — Python 3.14+
# ===========================================================================
section("8. Template strings (t-strings) — Python 3.14+")

# PEP 750: t"..." looks like an f-string but produces a Template OBJECT
# holding the literal parts and the interpolations separately, so a library
# (HTML, SQL, shell) can escape each value before joining. This is written
# inside eval() because t"..." is a SyntaxError on 3.13 and older.
try:
    tt = eval('t"host={host} load={load:.1f}"')
except SyntaxError:
    note("t-strings need Python 3.14+. Skipping this section.")
else:
    demo("type(tt).__name__")
    demo("tt.strings")                    # the literal pieces
    demo("[i.value for i in tt.interpolations]")
    demo("tt.interpolations[1].format_spec")
    # Rendering is YOUR job (that is the point): walk the parts and decide
    # how each value is converted. A real library would escape here.
    out = ""
    for literal, interp in zip(tt.strings, list(tt.interpolations) + [None]):
        out += literal
        if interp is not None:
            out += format(interp.value, interp.format_spec)
    demo("out")
    note("You rarely render t-strings by hand; libraries consume them.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_money(amount: float) -> str:
    """
    Format a dollar amount with a thousands separator and exactly two
    decimals. ex_money(1234.5) -> '$1,234.50'; ex_money(0) -> '$0.00'.
    """
    todo()


def ex_table_row(name: str, value: float, width: int = 12) -> str:
    """
    Return `name` left-aligned in `width` columns, then '|', then `value`
    right-aligned in 8 columns with one decimal.
    ex_table_row('cpu', 42.5) -> 'cpu         |    42.5'
    ex_table_row('hv-01', 7, width=8) -> 'hv-01   |     7.0'
    Hint: nested fields for the width.
    """
    todo()


def ex_percent(part: float, whole: float) -> str:
    """
    Return part/whole as a percentage with one decimal, e.g. '66.7%'.
    If whole is 0 return 'n/a' instead of crashing.
    ex_percent(2, 3) -> '66.7%'
    """
    todo()


def ex_hex_id(n: int) -> str:
    """
    Return n as a lowercase hex string with the 0x prefix, zero-padded so the
    whole thing is 6 characters. ex_hex_id(255) -> '0x00ff'; ex_hex_id(0) -> '0x0000'.
    Hint: the # flag and a zero-padded width (the prefix counts).
    """
    todo()


def ex_stamp(when: datetime, label: str) -> str:
    """
    Build a filename like '2026-12-02_0905_backup.log' from a datetime and a
    label: date, underscore, 24h hour+minute, underscore, label, '.log'.
    ex_stamp(datetime(2026, 12, 2, 9, 5), 'backup') -> '2026-12-02_0905_backup.log'
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("money", ex_money, "$1,234.50", 1234.5)
check("money: zero", ex_money, "$0.00", 0)
check("money: millions", ex_money, "$1,000,000.00", 1_000_000)

check("table_row", ex_table_row, "cpu         |    42.5", "cpu", 42.5)
check("table_row: custom width", ex_table_row, "hv-01   |     7.0", "hv-01", 7, 8)

check("percent", ex_percent, "66.7%", 2, 3)
check("percent: whole", ex_percent, "100.0%", 5, 5)
check("percent: zero whole", ex_percent, "n/a", 1, 0)

check("hex_id", ex_hex_id, "0x00ff", 255)
check("hex_id: zero", ex_hex_id, "0x0000", 0)

check("stamp", ex_stamp, "2026-12-02_0905_backup.log", datetime(2026, 12, 2, 9, 5), "backup")

summary()
