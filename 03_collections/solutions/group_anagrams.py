"""
Group Anagrams: worked solution

Idea: anagrams are identical once their letters are sorted. Use the sorted
letters as a dict key and append each word to the list under its key.

Time: O(n * k log k) for n words of length k. Space: O(n * k).

Usual mistake: using `set(word)` or the sum of the letter codes as the key. Both give
the same key to words that are not anagrams.
"""


from collections import defaultdict


def group_anagrams(strs: list[str]) -> list[list[str]]:
    groups: defaultdict[str, list[str]] = defaultdict(list)
    for word in strs:
        groups["".join(sorted(word))].append(word)
    return list(groups.values())
