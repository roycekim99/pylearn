"""
Longest Palindromic Substring: worked solution

Idea: every palindrome has a middle, which is either one character or the gap
between two. Try each middle, grow outward while both ends match, and remember
the longest piece you found.

Time: O(n^2). Space: O(1) besides the answer.

Usual mistake: growing only from single characters, which misses even lengths such
as "bb". Another one is looking for the longest piece shared by s and s[::-1],
which finds pieces that are not palindromes.
"""


def longest_palindrome(s: str) -> str:
    best = ""
    for middle in range(len(s)):
        for left, right in ((middle, middle), (middle, middle + 1)):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left, right = left - 1, right + 1
            if right - left - 1 > len(best):
                best = s[left + 1:right]
    return best
