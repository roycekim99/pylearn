"""
Car Fleet (LeetCode 853)
Pattern: Stack

Cars drive along a one-lane road toward a finish line at mile `target`. Car i
starts at mile position[i] and drives at speed[i] miles per hour. No car can
pass another. A faster car that catches a slower one slows down and they drive
on together as one group, called a fleet. A car that catches up exactly at the
finish line also joins that fleet. A car alone is a fleet too. Return how many
fleets reach the finish.

Examples:
    target = 10, position = [0, 5], speed = [2, 1]   ->  1   (they meet at 10)
    target = 10, position = [0, 5], speed = [1, 2]   ->  2   (never meet)

Constraints:
    1 <= len(position) == len(speed) <= 100_000
    0 < target <= 1_000_000
    0 <= position[i] < target, all positions are different
    0 < speed[i] <= 1_000_000
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def car_fleet(target: int, position: list[int], speed: list[int]) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(target, position, speed):
        return solve(target, position, speed)

    check("example: they meet exactly at the finish", run, 1, 10, [0, 5], [2, 1])
    check("example: the front car is faster", run, 2, 10, [0, 5], [1, 2])
    check("cars given out of order", run, 3, 12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3])
    check("one car", run, 1, 100, [3], [3])
    check("a chain of cars all join the slowest one", run, 1, 100, [0, 2, 4], [4, 2, 1])
    check("a slowed fleet is caught by a third car", run, 1, 20, [6, 8, 0], [3, 2, 4])
    check("same speed never merges", run, 3, 10, [1, 4, 7], [2, 2, 2])
    check("arrival times that are not whole numbers", run, 2, 10, [0, 7], [3, 1])
    n = 30_000
    check_fast("many cars that never meet", run, n, 1_000_000,
               list(range(n)), list(range(1, n + 1)))


run_problem(tests, car_fleet)
