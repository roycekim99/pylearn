"""
Implement Trie (Prefix Tree): worked solution

Idea: a tree of dicts, one level per letter. Words that start the same way
share the same path. A special key marks the nodes where a real word ends.

Time: O(length of the word) per call. Space: O(total letters inserted).

Usual mistake: leaving out the end mark, so that search("app") says True after
you only inserted "apple".
"""

END = "$"


class Trie:
    def __init__(self) -> None:
        self.root: dict = {}

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node[END] = True

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and END in node

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) is not None

    def _walk(self, text: str) -> dict | None:
        node = self.root
        for ch in text:
            node = node.get(ch)
            if node is None:
                return None
        return node
