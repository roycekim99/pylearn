# Heaps

A heap keeps the smallest item ready for you while new items keep arriving.
It is worth learning because "give me the next most urgent thing" comes up in
schedulers, in path finding and in many interview problems, and sorting the
whole list again each time is much slower.

Goals:
- use `heappush`, `heappop`, `heapify` and `heappushpop`
- get a max-heap by negating numbers
- order jobs with tuples and break ties on purpose
- know what each heap operation costs

Read `01_heapq.py`, then solve the problem in `problems/`:

1. find_median_from_data_stream
