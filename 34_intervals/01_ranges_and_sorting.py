"""
Intervals: ranges, overlap and sorting

Working with pairs of start and end values.
You should know tuples, sorting with a key and unpacking.
It matters in real code for calendars, bookings, outages and log windows.
"""

from operator import itemgetter

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Why this is worth learning
# ===========================================================================
section("1. Why this is worth learning")

# A shift, a booking and a server outage are all a start and an end. Most
# questions about them get much easier once the list is in the right order.

note("First decide whether ranges that only touch count as overlapping.")

# ===========================================================================
# 2. A range as a pair
# ===========================================================================
section("2. A range as a pair")

# Times here are hours on a 24 hour clock.
standup = (9, 10)
review = (14, 16)
start, end = review                  # unpacking
demo("end - start")

# This range includes its start and stops before its end, like range().
demo("10 in range(*standup)")

# ===========================================================================
# 3. Do two ranges share time?
# ===========================================================================
section("3. Do two ranges share time?")

# The shared part starts at the later start and ends at the earlier end. If
# that start is not before that end, there is no shared part.
def shared(a, b):
    return max(a[0], b[0]), min(a[1], b[1])

demo("shared((9, 12), (11, 15))")
demo("shared((9, 10), (10, 11))")    # start equals end: they only touch
demo("shared((9, 10), (13, 14))")    # start after end: far apart

# ===========================================================================
# 4. Sorting by start or by end
# ===========================================================================
section("4. Sorting by start or by end")

bookings = [(13, 14), (8, 18), (9, 10)]

# Tuples sort by the first item, then the second.
demo("sorted(bookings)")

# A key picks what to sort by.
demo("sorted(bookings, key=itemgetter(1))")
demo("sorted(bookings, key=lambda b: b[1] - b[0])")

# ===========================================================================
# 5. Events on a timeline
# ===========================================================================
section("5. Events on a timeline")

# You can also split each range into two events and walk through them in time
# order. Here the output is a readable log of a room.
meetings = [("ana", 9, 11), ("ben", 13, 14)]
events = []
for who, start, end in meetings:
    events.append((start, who, "arrives"))
    events.append((end, who, "leaves"))

for time, who, what in sorted(events):
    print(f"  {time:02d}:00  {who} {what}")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_overlap_hours(a: tuple, b: tuple) -> int:
    """
    Return how many hours the two (start, end) ranges share, never below 0.
    ex_overlap_hours((9, 12), (11, 15)) -> 1
    """
    todo()


def ex_busy_at(bookings: list, hour: int) -> int:
    """
    Count the bookings running at `hour`. A booking includes its start hour and
    not its end hour. ex_busy_at([(9, 11), (10, 12)], 10) -> 2
    """
    todo()


def ex_free_gaps(bookings: list, opens: int, closes: int) -> list:
    """
    The bookings do not overlap, lie inside opening hours and come in any
    order. Return the free (start, end) ranges in order.
    ex_free_gaps([(13, 14), (9, 10)], 8, 15) -> [(8, 9), (10, 13), (14, 15)]
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------

check("overlap", ex_overlap_hours, 1, (9, 12), (11, 15))
check("overlap, apart", ex_overlap_hours, 0, (9, 10), (13, 14))
check("overlap, one inside", ex_overlap_hours, 2, (8, 18), (9, 11))
check("busy", ex_busy_at, 2, [(9, 11), (10, 12)], 10)
check("busy at an end hour", ex_busy_at, 0, [(9, 11)], 11)
check("gaps", ex_free_gaps, [(8, 9), (10, 13), (14, 15)], [(13, 14), (9, 10)], 8, 15)
check("gaps, empty day", ex_free_gaps, [(8, 15)], [], 8, 15)
check("gaps, full day", ex_free_gaps, [], [(8, 12), (12, 15)], 8, 15)

summary()
