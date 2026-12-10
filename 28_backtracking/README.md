# Backtracking

Backtracking builds an answer one choice at a time and undoes a choice before
trying the next one. It is worth learning because "list every way to do this"
and "is there any way to do this" are common questions, and one small shape of
code answers most of them.

## Goals

- write a recursive function that chooses, recurses and undoes
- copy the path before you save it
- stop early when a choice cannot lead anywhere
- estimate how fast the number of choices grows

## Order

1. `01_choose_and_undo.py`
2. Problems, in this order: combination_sum, word_search
