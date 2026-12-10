"""
Backtracking: choose, explore, undo

Covers walking a tree of choices with recursion, saving copies and cutting off
dead ends. You should already know functions that call themselves and list
append and pop. Planners, puzzle solvers and test generators all do this.
"""

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. A tree of choices
# ===========================================================================
section("1. A tree of choices")

# You are packing for a run. Each item is either in the bag or left at home.
# Two choices per item means 2 * 2 * 2 outfits for three items.
items = ["cap", "gloves", "lamp"]
bags: list[list[str]] = []
bag: list[str] = []


def pack(i: int) -> None:
    if i == len(items):               # no items left to decide about
        bags.append(bag.copy())
        return
    bag.append(items[i])              # choose
    pack(i + 1)                       # explore
    bag.pop()                         # undo
    pack(i + 1)                       # explore without the item


pack(0)
demo("len(bags)")
for choice in bags:
    print(choice)
demo("bag")                           # empty again, because every append was undone

# ===========================================================================
# 2. Save a copy
# ===========================================================================
section("2. Save a copy")

# There is only one `path` list. Appending it stores a reference to that list,
# so later changes show up in what you saved.
path: list[int] = []
wrong: list[list[int]] = []
right: list[list[int]] = []
path.append(1)
wrong.append(path)
right.append(path.copy())
path.pop()
demo("wrong")
demo("right")

# ===========================================================================
# 3. Cut off dead ends
# ===========================================================================
section("3. Cut off dead ends")

# Door codes of length 3 from the digits 1 to 4, where digits must go up.
# Starting the loop after the last digit means bad codes are never built.
codes: list[str] = []


def extend(code: str, lowest: int) -> None:
    if len(code) == 3:
        codes.append(code)
        return
    for digit in range(lowest, 5):
        extend(code + str(digit), digit + 1)


extend("", 1)
demo("codes")
note("A new string per call needs no undo step. A shared list does.")

# ===========================================================================
# 4. Stop at the first answer
# ===========================================================================
section("4. Stop at the first answer")


# If you only need yes or no, return True as soon as one branch works.
# any() stops at the first True.
def can_reach(total: int, steps: list[int]) -> bool:
    if total == 0:
        return True
    return any(can_reach(total - s, steps) for s in steps if s <= total)


demo("can_reach(11, [4, 5])")
demo("can_reach(13, [4, 5])")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_bit_strings(n: int) -> list[str]:
    """Every string of n characters made of "0" and "1", in counting order.
    2 -> ["00", "01", "10", "11"]. 0 -> [""]."""
    todo()


def ex_no_double_rest(n: int) -> list[str]:
    """Training plans of n days using "R" (rest) and "T" (train), with no two
    rest days in a row, in alphabetical order. 2 -> ["RT", "TR", "TT"]."""
    todo()


def ex_dice_rolls(dice: int, total: int) -> list[list[int]]:
    """Every ordered list of `dice` rolls (1 to 6) that adds up to `total`, in
    ascending order. (2, 4) -> [[1, 3], [2, 2], [3, 1]]."""
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

check("bit_strings", ex_bit_strings, ["00", "01", "10", "11"], 2)
check("bit_strings of nothing", ex_bit_strings, [""], 0)
check("no_double_rest", ex_no_double_rest, ["RTR", "RTT", "TRT", "TTR", "TTT"], 3)
check("dice_rolls", ex_dice_rolls, [[1, 3], [2, 2], [3, 1]], 2, 4)
check("dice_rolls impossible", ex_dice_rolls, [], 2, 13)
check("dice_rolls three dice", ex_dice_rolls, [[1, 1, 2], [1, 2, 1], [2, 1, 1]], 3, 4)
summary()
