# Iterators & generators

Every `for` loop you have written talks to an iterator behind your back. This
chapter shows that conversation, then teaches you to write your own producers
with `yield`, so you can handle a million log lines (or an endless stream of
sensor readings) while holding only one of them in memory.

Goals:
- explain what `for` does with `iter()`, `next()` and `StopIteration`
- write a class that follows the iterator protocol, and know why you rarely need to
- write generator functions with `yield` and generator expressions
- chain generators into lazy pipelines and reach for `itertools` first
- hand work to a sub-generator with `yield from`, and talk back with `send`

Read in order: `01_the_iterator_protocol.py`, `02_generator_functions.py`,
`03_lazy_pipelines.py`, `04_itertools.py`, `05_yield_from_and_send.py`.

You should already have done Chapter 03 (comprehensions), Chapter 04
(functions) and Chapter 09 (classes and dunder methods).
