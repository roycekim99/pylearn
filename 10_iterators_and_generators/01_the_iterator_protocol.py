"""
The iterator protocol: what a for loop really does

An *iterable* is anything you can loop over. An *iterator* is the object
that remembers where you are in the loop. You should know loops (Chapter
02) and dunder methods (Chapter 09). In real code this explains why a file
can only be read once and why some "lists" come up empty the second time.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. iter() and next(): the loop by hand
# ===========================================================================
section("1. iter() and next(): the loop by hand")

hosts = ["app-01", "build-01", "storage-01"]

# iter() asks an iterable for a fresh iterator. next() asks that iterator
# for one more item.
it = iter(hosts)
demo("it")
demo("next(it)")
demo("next(it)")
demo("next(it)")

# Nothing left. The iterator says so by raising StopIteration.
demo("next(it)")
# next() takes a default if you would rather not deal with the exception.
demo("next(it, 'no more hosts')")
demo("hosts")                       # the list itself was never changed

# ===========================================================================
# 2. What `for` does for you
# ===========================================================================
section("2. What `for` does for you")

# `for h in hosts:` is short for this loop. Python calls iter() once, then
# next() again and again, and ends the loop on StopIteration, with no error.
it = iter(hosts)
while True:
    try:
        h = next(it)
    except StopIteration:
        break
    print(f"  visiting {h}")

# ===========================================================================
# 3. Iterable or iterator?
# ===========================================================================
section("3. Iterable or iterator?")

# Each iter() on a list gives a NEW iterator with its own position.
a = iter(hosts)
b = iter(hosts)
demo("next(a), next(a), next(b)")

# Calling iter() on an iterator returns the same object. That is why you can
# put an iterator in a for loop, and why it carries on from where it was.
demo("iter(a) is a")
demo("iter(hosts) is hosts")
demo("list(a)")                     # only what is left
demo("list(a)")                     # used up for good

# zip, map, enumerate, reversed and open files are all iterators. One pass.
pairs = zip(hosts, [22, 80, 445])
demo("list(pairs)")
demo("list(pairs)")                 # the classic "why is it empty?" bug

# `in` also moves an iterator forward while it searches.
numbers = iter([1, 2, 3, 4, 5])
demo("3 in numbers")
demo("list(numbers)")

# ===========================================================================
# 4. Writing an iterator class
# ===========================================================================
section("4. Writing an iterator class")

# Two methods make an iterator:
#   __iter__  returns self
#   __next__  returns the next item, or raises StopIteration
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1

c = Countdown(3)
demo("list(c)")
demo("list(c)")                     # empty: it remembers it already finished

# ===========================================================================
# 5. An iterable you can loop over twice
# ===========================================================================
section("5. An iterable you can loop over twice")

# Keep the data in one object and the position in another. __iter__ hands
# out a new iterator every time, so every loop starts at the beginning.
class Rack:
    def __init__(self, *names):
        self.names = names

    def __iter__(self):
        return Countup(self.names)

class Countup:
    def __init__(self, names):
        self.names, self.pos = names, 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.pos >= len(self.names):
            raise StopIteration
        self.pos += 1
        return self.names[self.pos - 1]

rack = Rack("app-01", "build-01")
demo("list(rack)")
demo("list(rack)")
demo("'build-01' in rack")          # `in` works because iteration works
demo("max(rack)")
note("That was a lot of typing for 'give me the names one by one'.",
     "Lesson 02 does the same job with one `yield`.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_first_two(items) -> tuple:
    """
    Return the first two items of any iterable as a tuple, using iter() and
    next(). Use None for a missing item. Do not call list() on items.
    ex_first_two("abc") -> ("a", "b").  ex_first_two([7]) -> (7, None).
    """
    todo()


def ex_manual_sum(items) -> int:
    """
    Add up the numbers in any iterable using `while True`, next() and
    `except StopIteration`. No for loop and no sum().
    ex_manual_sum([1, 2, 3]) -> 6.  Empty -> 0.
    """
    todo()


def ex_is_iterator(obj) -> bool:
    """
    True if obj is an iterator (iter(obj) gives obj itself), False if it is
    only iterable or not iterable at all.
    ex_is_iterator([1]) -> False.  ex_is_iterator(iter([1])) -> True.
    ex_is_iterator(5) -> False.
    """
    todo()


def ex_evens(limit: int):
    """
    Return an ITERATOR OBJECT of your own class (define it inside this
    function) that produces 0, 2, 4, ... below limit.
    list(ex_evens(7)) -> [0, 2, 4, 6].
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

def _taken(n):
    """How many items ex_first_two pulls from a source of n items."""
    source = iter(range(n))
    ex_first_two(source)
    return len(list(source))


check("first_two string", ex_first_two, ("a", "b"), "abc")
check("first_two short", ex_first_two, (7, None), [7])
check("first_two pulls only two", _taken, 8, 10)
check("manual_sum", ex_manual_sum, 6, [1, 2, 3])
check("manual_sum empty", ex_manual_sum, 0, iter([]))
check("is_iterator list", ex_is_iterator, False, [1])
check("is_iterator iterator", ex_is_iterator, True, iter([1]))
check("is_iterator int", ex_is_iterator, False, 5)
check("evens values", lambda: list(ex_evens(7)), [0, 2, 4, 6])
check("evens is an iterator", lambda: (lambda e: (iter(e) is e, next(e)))(ex_evens(3)), (True, 0))

summary()
