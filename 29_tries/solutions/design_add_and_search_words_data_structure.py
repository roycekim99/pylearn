"""
Design Add and Search Words Data Structure: worked solution

Idea: store the words in a trie. A normal letter follows one child. A dot tries
every child and succeeds if any of them can finish the word.

Time: add is O(length). Search is O(length) without dots, and each dot can
multiply the work by up to 26. Space: O(total letters added).

Usual mistake: returning the result of the first child under a dot, when a
later child might be the one that matches.
"""

END = "$"


class WordDictionary:
    def __init__(self) -> None:
        self.root: dict = {}

    def add_word(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node[END] = True

    def search(self, word: str) -> bool:
        def match(node: dict, i: int) -> bool:
            if i == len(word):
                return END in node
            ch = word[i]
            if ch == ".":
                return any(match(child, i + 1) for key, child in node.items() if key != END)
            return ch in node and match(node[ch], i + 1)

        return match(self.root, 0)
