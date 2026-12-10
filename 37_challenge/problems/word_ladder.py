"""
Word Ladder (LeetCode 127)
Pattern: Graphs

You get a `begin_word`, an `end_word` and a list of allowed words. In one step
you change exactly one letter, and the new word must be in the list. Return the
number of words in the shortest chain from begin_word to end_word, counting both
ends. Return 0 if there is no chain. begin_word does not have to be in the list.

Example:
    begin_word = "cold", end_word = "warm"
    words = ["cord", "card", "ward", "warm", "wold"]
    ->  5   (cold, cord, card, ward, warm)

Constraints:
    1 <= len(begin_word) <= 10
    end_word and every listed word have that same length
    1 <= len(words) <= 5000
    lowercase English letters only
    begin_word != end_word, and the listed words are all different
"""
from itertools import product

from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def ladder_length(begin_word: str, end_word: str, words: list[str]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(begin, end, words):
        return solve(begin, end, list(words))

    chain = ["cord", "card", "ward", "warm", "wold"]
    check("example: five words", run, 5, "cold", "warm", chain)
    check("end word missing from the list", run, 0, "cold", "warm", ["cord", "card", "ward"])
    check("end word cannot be reached", run, 0, "aaa", "ccc", ["aab", "ccc"])
    check("one letter words", run, 2, "a", "c", ["a", "b", "c"])
    check("one step", run, 2, "hot", "dot", ["dot"])
    check("shorter chain beats the first one found", run, 3, "aaa", "abb",
          ["baa", "bba", "bbb", "abb", "aab"])
    check("begin word is also in the list", run, 3, "aa", "bb", ["aa", "ab", "bb"])
    check("letters cannot be swapped in one step", run, 0, "ab", "ba", ["ba"])
    many = ["aaaaa" + "".join(p) for _, p in zip(range(4999), product("abcdefg", repeat=5))]
    many.append("z" * 10)
    check_fast("5000 words and no chain", run, 0, "a" * 10, "z" * 10, many)


run_problem(tests, ladder_length)
