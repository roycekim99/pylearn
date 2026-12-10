"""
Bits: operators and masks

How integers look in binary and how to change single bits.
You should know integers, loops and f-strings.
It matters in real code for permissions, flags, colours, network masks
and file formats.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Why this is worth learning
# ===========================================================================
section("1. Why this is worth learning")

# A file mode like 755, a subnet mask and a pixel colour are all several
# small values packed into one integer. The bit operators let you take them
# apart and put them together.

note("A bit is one binary digit. Bit 0 is the rightmost one.")

# ===========================================================================
# 2. Seeing the bits
# ===========================================================================
section("2. Seeing the bits")

demo("bin(10)")
demo("int('1010', 2)")
demo("f'{10:08b}'")                  # padded to 8 places
demo("(10).bit_length()")

# ===========================================================================
# 3. And, or, xor
# ===========================================================================
section("3. And, or, xor")

a, b = 0b1100, 0b1010
demo("f'{a & b:04b}'")               # 1 where both have a 1
demo("f'{a | b:04b}'")               # 1 where either has a 1
demo("f'{a ^ b:04b}'")               # 1 where they differ

# XOR with itself gives 0, and XOR with 0 changes nothing.
demo("a ^ a")
demo("a ^ 0")

# ===========================================================================
# 4. Shifting
# ===========================================================================
section("4. Shifting")

demo("1 << 4")                       # moves left, same as times 2 four times
demo("200 >> 3")                     # moves right, same as // 8

# ===========================================================================
# 5. Flags and masks
# ===========================================================================
section("5. Flags and masks")

# Each flag gets its own bit, and a mask is the number used to reach it.
WIFI, BLUETOOTH, GPS = 1 << 0, 1 << 1, 1 << 2
radios = WIFI | GPS

demo("radios")
demo("bool(radios & GPS)")
demo("bool(radios & BLUETOOTH)")

# A mask of eight ones keeps only the lowest byte.
demo("0x1234 & 0xFF")
demo("0x1234 >> 8")

# ===========================================================================
# 6. Negative numbers and fixed widths
# ===========================================================================
section("6. Negative numbers and fixed widths")

# Other languages store integers in a fixed number of bits. Python integers
# grow as needed, so a negative number acts as if it had endless leading 1s.
demo("bin(-5)")
demo("~5")                           # ~n is -n - 1

# A mask cuts a number to a width and shows how 8 bits would store it.
demo("f'{-5 & 0xFF:08b}'")
demo("-5 & 0xFF")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_set_bit(n: int, position: int) -> int:
    """Return n with the bit at position turned on. ex_set_bit(8, 0) -> 9"""
    todo()


def ex_clear_bit(n: int, position: int) -> int:
    """Return n with the bit at position turned off. ex_clear_bit(9, 0) -> 8"""
    todo()


def ex_permission_text(digit: int) -> str:
    """
    digit is 0 to 7, as in chmod: 4 is read, 2 is write, 1 is execute.
    Return three characters, with '-' where the flag is off.
    ex_permission_text(5) -> 'r-x'
    """
    todo()


def ex_pack_rgb(red: int, green: int, blue: int) -> int:
    """
    Each value is 0 to 255. Pack them into one integer with red highest.
    ex_pack_rgb(255, 128, 0) -> 0xFF8000
    """
    todo()

# --- CHECKS (read, don't edit) ---------------------------------------------

check("set bit", ex_set_bit, 9, 8, 0)
check("set a bit already on", ex_set_bit, 9, 9, 3)
check("clear bit", ex_clear_bit, 8, 9, 0)
check("clear a bit already off", ex_clear_bit, 8, 8, 1)
check("permission r-x", ex_permission_text, "r-x", 5)
check("permission none", ex_permission_text, "---", 0)
check("permission all", ex_permission_text, "rwx", 7)
check("pack orange", ex_pack_rgb, 0xFF8000, 255, 128, 0)
check("pack blue only", ex_pack_rgb, 255, 0, 0, 255)

summary()
