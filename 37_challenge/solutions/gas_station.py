"""
Gas Station: worked solution

Idea: if the total fuel covers the total cost, a start exists. Walk once. Whenever
the tank drops below zero, no station in the stretch you just drove can be the
start, so begin again at the next one.

Time: O(n). Space: O(1).

Usual mistake: trying a full drive from every station, or picking the station with the
largest single surplus.
"""


def can_complete_circuit(gas: list[int], cost: list[int]) -> int:
    if sum(gas) < sum(cost):
        return -1
    start = tank = 0
    for i, (g, c) in enumerate(zip(gas, cost)):
        tank += g - c
        if tank < 0:
            start, tank = i + 1, 0
    return start
