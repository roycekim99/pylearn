"""
datetime, timezones and the three clocks in `time`

Dates are where confident programmers write bugs. This lesson covers the
datetime family (date, time, datetime, timedelta), naive vs aware values,
UTC and zoneinfo, parsing/formatting, and the difference between the clocks
in the `time` module. You should know f-strings and tuples.
Why it matters: log timestamps, scheduling and "how long did that take?"
are in every real program, and each has a classic trap shown below.
"""

import time
from datetime import date, datetime, time as dtime, timedelta, timezone

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. The four types
# ===========================================================================
section("1. The four types")

d = date(2026, 12, 2)                   # a calendar day, no clock
t = dtime(14, 5, 9)                     # a wall-clock time, no day
dt = datetime(2026, 12, 2, 14, 5, 9)    # both together
span = timedelta(days=1, hours=6)       # a DURATION, not a point in time
demo("d.isoweekday()")                  # Monday=1 ... Sunday=7
demo("dt.date(), dt.time()")
demo("datetime.combine(d, t) == dt")
demo("span.total_seconds()")
demo("span.days, span.seconds")         # seconds is the leftover < 1 day
demo("dt + span")
demo("dt - datetime(2026, 1, 1)")       # datetime - datetime -> timedelta
demo("dt - d")                          # TypeError: date and datetime don't mix

# ===========================================================================
# 2. Naive vs aware
# ===========================================================================
section("2. Naive vs aware")

# A NAIVE datetime has no timezone. It is just numbers; Python can't know what
# instant it means. An AWARE one carries tzinfo. Mixing them is an error.
naive = datetime(2026, 12, 2, 9, 0)
aware = datetime(2026, 12, 2, 9, 0, tzinfo=timezone.utc)
demo("naive.tzinfo, aware.tzinfo")
demo("naive == aware")                  # False — not comparable, so not equal
demo("naive < aware")                   # TypeError
demo("naive.replace(tzinfo=timezone.utc) == aware")   # replace() just labels it

# datetime.utcnow() is deprecated since 3.12 because it returns a NAIVE value.
# Always ask for an aware "now":
now_utc = datetime.now(timezone.utc)
demo("now_utc.tzinfo")
demo("now_utc.utcoffset()")

# ===========================================================================
# 3. Real timezones with zoneinfo (3.9+)
# ===========================================================================
section("3. Real timezones with zoneinfo (3.9+)")

# timezone(timedelta(hours=9)) is a FIXED offset. zoneinfo knows about DST and
# history. It reads the system tz database (or the `tzdata` package on Windows).
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
try:
    seoul = ZoneInfo("Asia/Seoul")
    london = ZoneInfo("Europe/London")
    in_seoul = datetime(2026, 7, 1, 9, 0, tzinfo=seoul)
    demo("in_seoul.utcoffset()")
    demo("in_seoul.astimezone(timezone.utc)")     # astimezone CONVERTS the instant
    demo("in_seoul.astimezone(london).hour")
    # Pitfall: arithmetic on aware datetimes is WALL-CLOCK arithmetic across DST.
    before_dst_end = datetime(2026, 10, 24, 12, 0, tzinfo=london)
    after = before_dst_end + timedelta(days=1)
    demo("before_dst_end.utcoffset(), after.utcoffset()")
    demo("(after - before_dst_end)")                # says 1 day ...
    demo("(after.astimezone(timezone.utc) - before_dst_end.astimezone(timezone.utc))")  # ... really 25h
except ZoneInfoNotFoundError:
    note("No tz database on this machine — `pip install tzdata` would fix it.")
note("Rule: store and compute in UTC, convert to a local zone only for display.")

# ===========================================================================
# 4. Formatting and parsing
# ===========================================================================
section("4. Formatting and parsing")

demo("dt.isoformat()")                  # the format you should default to
demo("datetime.fromisoformat('2026-12-02T14:05:09+00:00')")
demo("datetime.fromisoformat('2026-12-02T14:05:09Z')")    # 'Z' accepted since 3.11
demo("dt.strftime('%Y-%m-%d %H:%M')")   # strftime: datetime -> str ("f" = format)
demo("dt.strftime('%a %d %b %Y')")
demo("datetime.strptime('02/12/2026 14:05', '%d/%m/%Y %H:%M')")   # str -> datetime ("p" = parse)
demo("datetime.strptime('2026-13-01', '%Y-%m-%d')")             # ValueError
demo("date.fromisoformat('2026-12-02')")
demo("dt.timestamp()")                  # seconds since 1970-01-01 UTC (naive -> assumes LOCAL time!)
demo("datetime.fromtimestamp(0, timezone.utc)")

# ===========================================================================
# 5. Three clocks in `time`
# ===========================================================================
section("5. Three clocks in `time`")

# time.time()       wall clock; can jump (NTP sync, user changes it). For "when".
# time.monotonic()  never goes backwards; arbitrary zero. For timeouts/elapsed.
# time.perf_counter() highest resolution monotonic clock. For benchmarking.
demo("round(time.time())")
demo("time.monotonic() > 0")
start = time.perf_counter()
time.sleep(0.02)                        # sleep blocks the whole thread
elapsed = time.perf_counter() - start
demo("elapsed >= 0.02")
demo("time.perf_counter_ns() > time.perf_counter()")   # _ns variants return ints
note("Never measure elapsed time with time.time() — if NTP steps the clock",
     "backwards, your 'duration' goes negative.")

# ===========================================================================
# 6. Date arithmetic pitfalls
# ===========================================================================
section("6. Date arithmetic pitfalls")

demo("timedelta(months=1)")             # TypeError: no such thing, months vary
demo("date(2026, 1, 31).replace(month=2)")   # ValueError: Feb 31
import calendar
demo("calendar.monthrange(2026, 2)")    # (weekday of the 1st, days in month)
demo("date(2026, 12, 2) + timedelta(weeks=52) == date(2027, 12, 2)")  # 2027 isn't 52 weeks on
demo("(date(2027, 1, 1) - date(2026, 1, 1)).days")
demo("date(2026, 3, 1) - timedelta(days=1)")   # the day before March 1 in a non-leap year

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_days_until(start: date, end: date) -> int:
    """
    Number of days from start to end (negative if end is earlier).
    ex_days_until(date(2026, 1, 1), date(2026, 1, 31)) -> 30
    """
    todo()


def ex_parse_log_timestamp(s: str) -> datetime:
    """
    Parse a log timestamp like '2026-12-02 14:05:09' into a naive datetime.
    ex_parse_log_timestamp('2026-12-02 14:05:09') -> datetime(2026, 12, 2, 14, 5, 9)
    """
    todo()


def ex_to_utc_iso(dt_aware: datetime) -> str:
    """
    Convert an AWARE datetime to UTC and return its isoformat() string.
    ex_to_utc_iso(datetime(2026, 1, 1, 9, 0, tzinfo=timezone(timedelta(hours=9))))
        -> '2026-01-01T00:00:00+00:00'
    """
    todo()


def ex_add_business_days(d: date, n: int) -> date:
    """
    Add n business days (skip Saturday and Sunday). n >= 0.
    ex_add_business_days(date(2026, 12, 4), 1) -> date(2026, 12, 7)   # Fri + 1 = Mon
    ex_add_business_days(date(2026, 12, 2), 0) -> date(2026, 12, 2)
    """
    todo()


def ex_elapsed_ms(fn) -> float:
    """
    Call fn() once and return how long it took in MILLISECONDS, measured with
    the right clock for benchmarking. ex_elapsed_ms(lambda: None) -> ~0.001
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("days_until", ex_days_until, 30, date(2026, 1, 1), date(2026, 1, 31))
check("days_until negative", ex_days_until, -1, date(2026, 1, 2), date(2026, 1, 1))
check("parse_log_timestamp", ex_parse_log_timestamp, datetime(2026, 12, 2, 14, 5, 9), "2026-12-02 14:05:09")
kst = timezone(timedelta(hours=9))
check("to_utc_iso", ex_to_utc_iso, "2026-01-01T00:00:00+00:00", datetime(2026, 1, 1, 9, 0, tzinfo=kst))
check("to_utc_iso already utc", ex_to_utc_iso, "2026-06-01T12:30:00+00:00",
      datetime(2026, 6, 1, 12, 30, tzinfo=timezone.utc))
check("business days Fri+1", ex_add_business_days, date(2026, 12, 7), date(2026, 12, 4), 1)
check("business days Wed+5", ex_add_business_days, date(2026, 12, 9), date(2026, 12, 2), 5)
check("business days zero", ex_add_business_days, date(2026, 12, 2), date(2026, 12, 2), 0)
check("elapsed_ms sleep", ex_elapsed_ms, lambda ms: 8 <= ms < 500, lambda: time.sleep(0.01))
check("elapsed_ms instant", ex_elapsed_ms, lambda ms: 0 <= ms < 50, lambda: None)

summary()
