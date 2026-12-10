"""
Reconstruct Itinerary (LeetCode 332)
Pattern: Advanced graphs

You get a pile of plane tickets, each a pair [from, to] of airport codes. The
trip starts at "JFK" and uses every ticket exactly once. Return the airports in
the order you visit them. If more than one order works, return the one that
comes first alphabetically when compared airport by airport.

Examples:
    [["MUC","LHR"], ["JFK","MUC"], ["SFO","SJC"], ["LHR","SFO"]]
        ->  ["JFK","MUC","LHR","SFO","SJC"]
    [["JFK","SFO"], ["JFK","ATL"], ["SFO","ATL"], ["ATL","JFK"], ["ATL","SFO"]]
        ->  ["JFK","ATL","JFK","SFO","ATL","SFO"]

Constraints:
    1 <= len(tickets) <= 300
    airport codes are 3 uppercase English letters
    from != to
    at least one order uses all the tickets
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def find_itinerary(tickets: list[list[str]]) -> list[str]:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(tickets):
        return solve([list(t) for t in tickets])

    check("example: one possible route", run, ["JFK", "MUC", "LHR", "SFO", "SJC"],
          [["MUC", "LHR"], ["JFK", "MUC"], ["SFO", "SJC"], ["LHR", "SFO"]])
    check("example: pick the alphabetically first route", run,
          ["JFK", "ATL", "JFK", "SFO", "ATL", "SFO"],
          [["JFK", "SFO"], ["JFK", "ATL"], ["SFO", "ATL"], ["ATL", "JFK"], ["ATL", "SFO"]])
    check("one ticket", run, ["JFK", "AAA"], [["JFK", "AAA"]])
    check("the first choice alphabetically is a dead end", run, ["JFK", "NRT", "JFK", "KUL"],
          [["JFK", "KUL"], ["JFK", "NRT"], ["NRT", "JFK"]])
    check("the same ticket twice", run, ["JFK", "AAA", "JFK", "AAA"],
          [["JFK", "AAA"], ["JFK", "AAA"], ["AAA", "JFK"]])

    spokes = [f"L{chr(65 + i)}A" for i in range(12)]
    tickets = [["JFK", "KKK"], ["KKK", "JFK"], ["JFK", "AAA"], ["AAA", "HUB"]]
    route = ["JFK", "KKK", "JFK", "AAA", "HUB"]
    for spoke in spokes:
        tickets += [["HUB", spoke], [spoke, "HUB"]]
        route += [spoke, "HUB"]
    check_fast("an early wrong turn followed by many loops", run, route, tickets)


run_problem(tests, find_itinerary)
