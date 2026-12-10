"""
Implement Trie (Prefix Tree) (LeetCode 208)
Pattern: Tries

Build a class `Trie` that stores words and answers questions about them.
`insert(word)` adds a word. `search(word)` is True only if that exact word was
inserted. `starts_with(prefix)` is True if any inserted word begins with
`prefix`.

Examples:
    insert("apple"), search("apple")   ->  True
    search("app")                      ->  False
    starts_with("app")                 ->  True

Constraints:
    1 <= len(word), len(prefix) <= 2_000
    words and prefixes hold lowercase English letters only
    at most 30_000 calls in total
"""
from itertools import islice, product

from toolkit import check, check_fast, drive, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

class Trie:
    def __init__(self) -> None:
        todo()

    def insert(self, word: str) -> None:
        todo()

    def search(self, word: str) -> bool:
        todo()

    def starts_with(self, prefix: str) -> bool:
        todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(words, method, queries):
        calls = [("insert", w) for w in words] + [(method, q) for q in queries]
        return drive(solve, (), calls)[len(words):]

    check("example: full word and its prefix", drive,
          [None, True, False, True, None, True], solve, (),
          [("insert", "apple"), ("search", "apple"), ("search", "app"),
           ("starts_with", "app"), ("insert", "app"), ("search", "app")])
    check("nothing inserted yet", drive, [False, False], solve, (),
          [("search", "a"), ("starts_with", "a")])
    check("a longer query than any word", run, [False, False], ["car"], "search", ["cart", "carts"])
    check("a prefix longer than any word", run, [False], ["car"], "starts_with", ["cart"])
    check("the end of a word is not a prefix", run, [False], ["apple"], "starts_with", ["ple"])
    check("a word is a prefix of itself", run, [True], ["dog"], "starts_with", ["dog"])
    check("short word inserted after a long one", run, [True, True, False],
          ["cartoon", "car"], "search", ["car", "cartoon", "cart"])
    check("words on separate branches", run, [True, True, False],
          ["ab", "ba"], "search", ["ab", "ba", "aa"])
    check("the same word inserted twice", run, [True], ["hi", "hi"], "search", ["hi"])
    check("the longest word allowed", run, [True, False], ["a" * 2000], "search",
          ["a" * 2000, "a" * 1999])

    words = ["".join(p) for p in islice(product("abcdefghij", repeat=5), 8000)]
    check_fast("8_000 words and 8_000 prefix questions", run, [False] * 8000,
               words, "starts_with", ["zz"] * 8000)


run_problem(tests, Trie)
