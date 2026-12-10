"""
Encode and Decode Strings (LeetCode 271)
Pattern: Arrays and hashing

Write a class with two methods. `encode(strs)` turns a list of strings into one
string. `decode(text)` turns that string back into the same list.

The two calls may happen on different objects, as if one machine sends the
text and another receives it, so decode can only use what is in the text. The
strings can hold any character, including whatever you pick as a separator.

Examples:
    encode(["red", "blue"])     ->  one string, in a format you choose
    decode(that string)         ->  ["red", "blue"]
    [""] must come back as [""]

Constraints:
    1 <= len(strs) <= 200
    0 <= len(strs[i]) <= 200
    strs[i] can hold any of the 256 ASCII characters
"""
from toolkit import check, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

class Codec:
    def __init__(self):
        todo()

    def encode(self, strs: list[str]) -> str:
        todo()

    def decode(self, text: str) -> list[str]:
        todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def round_trip(strs):
        text = solve().encode(list(strs))
        if not isinstance(text, str):
            return f"encode returned {type(text).__name__}, not str"
        return solve().decode(text)

    def case(name, strs):
        check(name, round_trip, strs, strs)

    case("example: two words", ["neet", "code"])
    case("example: words and a colon", ["we", "say", ":", "yes"])
    case("one empty string", [""])
    case("several empty strings", ["", "", ""])
    case("empty strings between words", ["", "a", ""])
    case("common separator characters", ["a,b", "c;d", "e|f", "#", " ", "\n", "\x00"])
    case("text that looks like a length header", ["3#abc", "12", "#", "0#", "1:x"])
    case("quotes and backslashes", ['"', "'", "\\", "['a', 'b']"])
    case("all 256 characters", ["".join(map(chr, range(200))), "".join(map(chr, range(200, 256)))])
    case("the most and longest strings", ["z" * 200] * 200)


run_problem(tests, Codec)
