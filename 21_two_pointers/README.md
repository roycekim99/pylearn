# Two pointers

Many list problems look like they need a loop inside a loop. With two indexes
that each move in one direction you can often answer them in a single pass, and
the code stays short. This is worth learning early because sliding windows and
binary search build on the same habit of moving indexes with a reason.

## Goals

- Walk a list from both ends and know when to stop.
- Use a read index and a write index to change a list in place.
- Step through two sorted lists together.
- Say why moving one index cannot lose the answer.

## Order

1. `01_two_pointers.py`
2. Problems: container_with_most_water, three_sum
