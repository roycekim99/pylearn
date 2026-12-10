"""
Alien Dictionary: worked solution

Idea: compare each word with the next one. The first position where they differ
tells you one rule: this letter comes before that letter. Those rules make a
graph, and any order that respects it (a topological sort) is an answer. If you
cannot place every letter, the rules go in a circle.

Time: O(total letters). Space: O(1), since there are at most 26 letters.

Usual mistake: forgetting that ["abc", "ab"] is impossible. The other one is
reading rules from letters after the first difference.
"""


def alien_order(words: list[str]) -> str:
    after: dict[str, set[str]] = {ch: set() for word in words for ch in word}
    waiting = dict.fromkeys(after, 0)
    for first, second in zip(words, words[1:]):
        for a, b in zip(first, second):
            if a != b:
                if b not in after[a]:
                    after[a].add(b)
                    waiting[b] += 1
                break
        else:
            if len(first) > len(second):
                return ""
    order = [ch for ch in after if waiting[ch] == 0]
    for ch in order:                        # the list grows while you walk it
        for other in after[ch]:
            waiting[other] -= 1
            if waiting[other] == 0:
                order.append(other)
    return "".join(order) if len(order) == len(after) else ""
