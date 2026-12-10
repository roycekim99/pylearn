"""
Word Search II (LeetCode 212)
Pattern: Tries

You get a grid of letters `board` and a list of `words`. Return every word you
can spell by walking the grid, stepping up, down, left or right, without using
a cell twice in the same word. List each found word once, in any order.

Examples:
    board rows "oaan", "etae", "ihkr", "iflv",
    words ["oath", "pea", "eat", "rain"]        ->  ["oath", "eat"]
    board rows "ab", "cd", words ["abcb"]       ->  []

Constraints:
    1 <= rows, columns <= 12
    1 <= len(words) <= 30_000
    1 <= len(words[i]) <= 10
    board and words hold lowercase English letters, all words are different
"""
from itertools import product

from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def find_words(board: list[list[str]], words: list[str]) -> list[str]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def found(rows, words):
        return sorted(solve([list(r) for r in rows], list(words)))

    grid = ["oaan", "etae", "ihkr", "iflv"]
    check("example: two of four words", found, ["eat", "oath"], grid,
          ["oath", "pea", "eat", "rain"])
    check("example: no cell twice", found, [], ["ab", "cd"], ["abcb"])
    check("one cell", found, ["a"], ["a"], ["a", "b", "aa"])
    check("a word that appears in many places is listed once", found, ["aa"], ["aa", "aa"], ["aa"])
    check("a word and a longer word that starts with it", found,
          ["ab", "abc", "abcd"], ["abcd"], ["ab", "abc", "abcd", "abcde"])
    check("two words that share a start", found, ["abx"], ["ab", "dx"], ["abd", "abx"])
    check("cells are free again for the next word", found, ["ab", "ba"], ["ab"], ["ab", "ba"])
    check("a dead end does not block another path", found, ["abceseeefs"],
          ["abce", "sfes", "adee"], ["abceseeefs"])

    board = ["ab" * 6 if r % 2 == 0 else "ba" * 6 for r in range(10)]
    board += ["z" * 12, "cdefghcdefgh"]
    missing = ["ab" + "".join(p) for p in product("cdefgh", repeat=5)]
    check_fast("7_000+ words on a 12 by 12 board", found, ["ab", "aba", "cdefgh"],
               board, missing + ["ab", "aba", "cdefgh"])


run_problem(tests, find_words)
