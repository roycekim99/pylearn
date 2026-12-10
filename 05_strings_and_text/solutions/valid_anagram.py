"""
Valid Anagram: worked solution

Idea: count the letters of each string and compare the two counts.
`Counter` does the counting for you.

Time: O(n). Space: O(1), since there are only 26 letters.

Usual mistake: comparing `set(s)` and `set(t)`. A set forgets how many times each
letter appeared.
"""


from collections import Counter


def valid_anagram(s: str, t: str) -> bool:
    return Counter(s) == Counter(t)
