"""
Word Ladder: worked solution

Idea: breadth-first search over words. To find neighbours quickly, file every
word under each pattern with one letter blanked out, such as "c*ld". Words that
share a pattern are one step apart.

Time: O(words * length^2). Space: O(words * length^2).

Usual mistake: comparing every word with every other word, or using depth-first
search, which does not give the shortest chain.
"""
from collections import defaultdict


def ladder_length(begin_word: str, end_word: str, words: list[str]) -> int:
    def patterns(word: str):
        return (word[:i] + "*" + word[i + 1:] for i in range(len(word)))

    groups: defaultdict[str, list[str]] = defaultdict(list)
    for word in words:
        for p in patterns(word):
            groups[p].append(word)

    seen = {begin_word}
    edge, length = [begin_word], 1
    while edge:
        reached = []
        for word in edge:
            if word == end_word:
                return length
            for p in patterns(word):
                for other in groups.pop(p, ()):
                    if other not in seen:
                        seen.add(other)
                        reached.append(other)
        edge, length = reached, length + 1
    return 0
