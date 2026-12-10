# Binary search

When data is in order, one look at the middle tells you which half to keep. The
idea is small, but the edges are easy to get wrong, so it is worth learning one
loop well and knowing what `lo` and `hi` mean in it.

## Goals

- Write a binary search that stops and handles "not there".
- Search for the first position where a condition turns true.
- Use `bisect_left`, `bisect_right` and `insort`.
- Search a range of possible answers when there is no list.

## Order

1. `01_binary_search.py`
2. Problems: find_minimum_in_rotated_sorted_array,
   search_in_rotated_sorted_array
