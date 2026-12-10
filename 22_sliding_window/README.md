# Sliding window

A window is a stretch of items that sit next to each other. When it moves one
step, only one item enters or leaves, so you can update your answer instead of
computing it again. This is how you turn a slow check of every stretch into a
single pass.

## Goals

- Move a fixed-size window by adding one item and removing one.
- Grow and shrink a window until a rule holds again.
- Track what is inside a window with a dict of counts.
- Tell when a window is the wrong tool, for example with negative numbers.

## Order

1. `01_sliding_window.py`
2. Problems: best_time_to_buy_and_sell_stock,
   longest_substring_without_repeating_characters,
   longest_repeating_character_replacement, minimum_window_substring
