"""
Design Add and Search Words Data Structure (LeetCode 211)
Pattern: Tries

Build a class `WordDictionary`. `add_word(word)` stores a word.
`search(word)` is True if some stored word matches. In the search string a dot
"." stands for exactly one letter, any letter.

Examples:
    add_word("tin"), add_word("ton")
    search("t.n")   ->  True
    search("t.")    ->  False

Constraints:
    1 <= len(word) <= 25
    added words hold lowercase English letters only
    search strings hold lowercase letters and ".", with at most 2 dots
    at most 10_000 calls in total
"""
from itertools import islice, product

from toolkit import check, check_fast, drive, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

class WordDictionary:
    def __init__(self) -> None:
        todo()

    def add_word(self, word: str) -> None:
        todo()

    def search(self, word: str) -> bool:
        todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(words, queries):
        calls = [("add_word", w) for w in words] + [("search", q) for q in queries]
        return drive(solve, (), calls)[len(words):]

    words = ["bad", "dad", "mad"]
    check("example: exact words", run, [False, True], words, ["pad", "bad"])
    check("example: dots", run, [True, True], words, [".ad", "b.."])
    check("empty dictionary", run, [False, False], [], ["a", "."])
    check("a prefix is not a word", run, [False, False], words, ["ba", "b."])
    check("longer than every stored word", run, [False, False], words, ["bads", "bad."])
    check("a dot is exactly one letter", run, [False, False], ["ab"], ["a.b", ".ab"])
    check("a dot has to try every branch", run, [True, True], ["ab", "cd"], [".d", ".b"])
    check("two dots", run, [True, False], ["abc"], ["..c", "..a"])
    check("search between two adds", drive, [None, False, None, True], solve, (),
          [("add_word", "a"), ("search", "ab"), ("add_word", "ab"), ("search", "a.")])
    check("the longest word allowed", run, [True, False], ["q" * 25],
          ["q" * 23 + "..", "q" * 24])

    many = ["".join(p) for p in islice(product("abcdefghij", repeat=6), 5000)]
    check_fast("5_000 words and 5_000 searches", run, [False] * 5000, many, ["aaaa.z"] * 5000)


run_problem(tests, WordDictionary)
