"""
Group Anagrams (LeetCode 49)
Pattern: Arrays and hashing

You get a list of words `strs`. Two words are anagrams when they use exactly
the same letters, each the same number of times. Put anagrams together and
return a list of groups. The groups, and the words inside a group, can be in
any order. A word that appears twice in the input appears twice in its group.

Examples:
    ["pat", "tap", "dog", "apt", "god"]  ->  [["pat", "tap", "apt"], ["dog", "god"]]
    [""]                                 ->  [[""]]

Constraints:
    1 <= len(strs) <= 10_000
    0 <= len(strs[i]) <= 100
    strs[i] holds only lowercase English letters
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def group_anagrams(strs: list[str]) -> list[list[str]]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def groups(strs):
        return sorted(sorted(group) for group in solve(strs))

    check("example: three groups", groups, [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]],
          ["eat", "tea", "tan", "ate", "nat", "bat"])
    check("one empty string", groups, [[""]], [""])
    check("one letter", groups, [["a"]], ["a"])
    check("duplicate words are all kept", groups, [["", ""], ["ab", "ab", "ba"]],
          ["ab", "", "ba", "ab", ""])
    check("same set of letters, different counts", groups, [["aab"], ["abb"]], ["aab", "abb"])
    check("same letter total, different letters", groups, [["ad"], ["bc"]], ["ad", "bc"])
    words = ["a" * 90 + "".join("bcdefghijk"[int(d)] for d in f"{i:010d}") for i in range(10_000)]
    wanted = {}
    for word in words:
        wanted.setdefault("".join(sorted(word)), []).append(word)
    check_fast("largest input with many groups", groups,
               sorted(sorted(group) for group in wanted.values()), words)


run_problem(tests, group_anagrams)
