"""
Encode and Decode Strings: worked solution

Idea: write each string as its length, a "#", then the string. When you
decode, read digits up to the "#", then take exactly that many characters. The
content is never searched, so it can hold anything.

Time: O(total length). Space: O(total length).

Usual mistake: joining with a separator and splitting on it. The separator can also
appear inside a string.
"""


class Codec:
    def encode(self, strs: list[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, text: str) -> list[str]:
        out = []
        i = 0
        while i < len(text):
            mark = text.index("#", i)
            start = mark + 1
            i = start + int(text[i:mark])
            out.append(text[start:i])
        return out
