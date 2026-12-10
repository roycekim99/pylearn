"""
Car Fleet: worked solution

Idea: sort the cars from nearest to the finish to farthest. For each car,
compute the time it would need if the road were empty. If that is longer than
the time of the fleet ahead, it never catches up and starts a new fleet.
Otherwise it joins the fleet ahead.

Time: O(n log n) for the sort. Space: O(n).

Usual mistake: comparing speeds only, or comparing a car with the single car
ahead of it. A car that was slowed down arrives at the time of its fleet.
"""


def car_fleet(target: int, position: list[int], speed: list[int]) -> int:
    fleets = 0
    slowest = 0.0
    for start, rate in sorted(zip(position, speed), reverse=True):
        hours = (target - start) / rate
        if hours > slowest:
            fleets += 1
            slowest = hours
    return fleets
