"""
Alien Dictionary (LeetCode 269)
Pattern: Graphs

Another language uses lowercase English letters, but its alphabet is in an
unknown order. You get `words` that are already sorted by that alphabet. Return
a string with every letter that appears in the words, each one once, in an
order that agrees with the sorting. If several orders work, return any of them.
If no order can explain the list, return "".

As in English, a word comes before any longer word that starts with it.

Examples:
    words = ["ba", "bc", "ac"]   ->  "bac"  (a is before c, b is before a)
    words = ["m", "n", "m"]      ->  ""

Constraints:
    1 <= len(words) <= 100
    1 <= len(words[i]) <= 100
    words[i] holds lowercase English letters only
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def alien_order(words: list[str]) -> str:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def order(words):
        return solve(list(words))

    def valid_for(words):
        def agrees(got):
            if not isinstance(got, str) or sorted(got) != sorted(set("".join(words))):
                return False
            keys = [[got.index(ch) for ch in word] for word in words]
            return keys == sorted(keys)
        return agrees

    def good(name, words):
        check(name, order, valid_for(words), words)

    def impossible(name, words):
        check(name, order, "", words)

    good("example: five words", ["wrt", "wrf", "er", "ett", "rftt"])
    good("example: two letters", ["z", "x"])
    impossible("example: the order goes in a circle", ["z", "x", "z"])
    good("a single word, any order of its letters", ["banana"])
    good("the same word twice", ["ab", "ab"])
    good("letters that no pair says anything about", ["qz", "qy"])
    good("only the first different letter counts", ["ab", "ba"])
    good("the same rule learned several times", ["aa", "ab", "ba", "bb"])
    good("a short word before its longer form", ["ab", "abc"])
    impossible("a longer word before its own start", ["abc", "ab"])
    impossible("a bad prefix late in the list", ["x", "yz", "y"])
    impossible("a circle of three letters", ["a", "b", "c", "a"])


run_problem(tests, alien_order)
