"""
Word Break (LeetCode 139)
Pattern: 1-D dynamic programming

You get a string `s` and a list of words `word_dict`. Return True if `s` can be
cut into pieces that are all words from the list. You may use a word as many
times as you like, and you do not have to use every word.

Examples:
    s = "leetcode", word_dict = ["leet", "code"]      ->  True
    s = "applepenapple", word_dict = ["apple", "pen"] ->  True
    s = "catsandog", word_dict = ["cats", "dog", "sand", "and", "cat"]  ->  False

Constraints:
    1 <= len(s) <= 300
    1 <= len(word_dict) <= 1000
    1 <= len(word_dict[i]) <= 20
    s and the words contain only lowercase English letters
    all words are different
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def word_break(s: str, word_dict: list[str]) -> bool:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):

    check("example: two words", solve, True, "leetcode", ["leet", "code"])
    check("example: a word used twice", solve, True, "applepenapple", ["apple", "pen"])
    check("example: no way to finish", solve, False,
          "catsandog", ["cats", "dog", "sand", "and", "cat"])
    check("one letter", solve, True, "a", ["a"])
    check("a letter is missing from the words", solve, False, "ab", ["a"])
    check("longest first word is the wrong cut", solve, True, "cars", ["car", "ca", "rs"])
    check("shortest first word is the wrong cut", solve, True,
          "goalspecial", ["go", "goal", "goals", "special"])
    check("needs a mix of lengths", solve, True, "aaaaaaa", ["aaaa", "aaa"])
    check_fast("many ways to cut, none work", solve, False,
               "a" * 150 + "b", ["a" * k for k in range(1, 11)])


run_problem(tests, word_break)
