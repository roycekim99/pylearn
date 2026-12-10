"""
Graphs: neighbours, seen sets and queues

Covers storing a graph, walking it without looping and counting steps with
breadth-first search. You should already know dicts, sets and deque. Network
maps, dependency installs and route planners are all graphs.
"""

from collections import defaultdict, deque

from toolkit import section, note, demo, todo, check, summary, exercises_block

# ===========================================================================
# 1. Storing a graph
# ===========================================================================
section("1. Storing a graph")

# Your cables are a list of pairs. To ask "what is plugged into the switch?"
# you want a dict from each machine to its neighbours (an adjacency list).
cables = [("router", "switch"), ("switch", "app-01"), ("switch", "storage-01"),
          ("storage-01", "router")]

net: dict[str, list[str]] = defaultdict(list)
for a, b in cables:
    net[a].append(b)
    net[b].append(a)                  # a cable works both ways

demo("net['switch']")
demo("net['router']")

# ===========================================================================
# 2. Walking without going in circles
# ===========================================================================
section("2. Walking without going in circles")

# router -> switch -> storage-01 -> router is a loop. A `seen` set makes sure each
# machine is pushed onto the stack only once.
seen = {"router"}
stack = ["router"]
while stack:
    here = stack.pop()
    print("visiting", here)
    for other in net[here]:
        if other not in seen:
            seen.add(other)           # mark it when you push it, not when you visit
            stack.append(other)

demo("sorted(seen)")

# ===========================================================================
# 3. Fewest steps: breadth-first search
# ===========================================================================
section("3. Fewest steps: breadth-first search")

# Take from the front of a queue and you visit everything 1 step away, then
# everything 2 steps away, and so on. A dict of distances doubles as `seen`.
hops = {"app-01": 0}
queue = deque(["app-01"])
while queue:
    here = queue.popleft()
    for other in net[here]:
        if other not in hops:
            hops[other] = hops[here] + 1
            queue.append(other)

demo("hops")

# ===========================================================================
# 4. A grid is a graph too
# ===========================================================================
section("4. A grid is a graph too")

# You do not need to build a dict. The neighbours of a square are the squares
# up, down, left and right that are still on the map.
floor = ["..#",
         "...",
         "#.."]


def neighbours(r: int, c: int) -> list[tuple[int, int]]:
    around = [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]
    return [(y, x) for y, x in around
            if 0 <= y < len(floor) and 0 <= x < len(floor[0]) and floor[y][x] == "."]


demo("neighbours(0, 0)")
demo("neighbours(1, 2)")
note("Check the bounds first: floor[-1] is the last row, not an error.")

# ===========================================================================
# EXERCISES
# ===========================================================================
exercises_block()

# --- YOUR CODE -------------------------------------------------------------
# Replace each todo() with a real implementation; the docstring is the spec.
# Everything above the CHECKS line is yours to edit.

def ex_follows(pairs: list[tuple[str, str]]) -> dict[str, list[str]]:
    """Each pair (a, b) means a follows b, one way only. Return a dict from
    each follower to the sorted list of who they follow.
    [("ann", "bo"), ("ann", "al")] -> {"ann": ["al", "bo"]}."""
    todo()


def ex_reachable(links: dict[str, list[str]], start: str) -> list[str]:
    """links maps a page to the pages it links to. Return every page you can
    get to from start, including start, sorted. A page may be missing from the
    dict, which means it links nowhere."""
    todo()


def ex_hops(links: dict[str, list[str]], start: str, goal: str) -> int:
    """Fewest clicks from start to goal, or -1 if there is no way.
    start == goal -> 0."""
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------
# check(name, fn, expected, *args) calls fn(*args) and compares the result with
# expected (a value, or a predicate function). summary() prints the score.

site = {"home": ["blog", "about"], "blog": ["post", "home"],
        "about": ["post"], "post": ["thanks"], "orphan": ["home"]}

check("follows", ex_follows, {"ann": ["al", "bo"]}, [("ann", "bo"), ("ann", "al")])
check("follows empty", ex_follows, {}, [])
check("reachable", ex_reachable, ["about", "blog", "home", "post", "thanks"], site, "home")
check("reachable dead end", ex_reachable, ["thanks"], site, "thanks")
check("hops", ex_hops, 3, site, "home", "thanks")
check("hops to itself", ex_hops, 0, site, "blog", "blog")
check("hops no way", ex_hops, -1, site, "home", "orphan")
summary()
