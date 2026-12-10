# Dynamic programming in one dimension

Many questions about a sequence or a number can be answered from the answers to
smaller versions of the same question. When those smaller questions repeat,
writing each answer down turns a program that would run for years into one that
runs at once.

## Goals

- Spot a recursion that solves the same thing many times.
- Add a memo with `functools.cache`.
- Turn a memo into a table filled from the smallest case up.
- Keep only the last few values when that is all you read.

## Problems, in a suggested order

1. Climbing Stairs
2. House Robber
3. House Robber II
4. Coin Change
5. Maximum Product Subarray
6. Longest Increasing Subsequence
7. Decode Ways
8. Word Break
9. Palindromic Substrings
10. Longest Palindromic Substring
