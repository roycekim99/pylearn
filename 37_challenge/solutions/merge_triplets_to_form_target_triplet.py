"""
Merge Triplets to Form Target Triplet: worked solution

Idea: a triplet with any value above the target can never be used. Merge all the
others and see whether each of the three target values shows up.

Time: O(n). Space: O(1).

Usual mistake: taking the maximum of each column over every triplet, including ones that
overshoot.
"""


def merge_triplets(triplets: list[list[int]], target: list[int]) -> bool:
    found = set()
    for triplet in triplets:
        if all(v <= t for v, t in zip(triplet, target)):
            found.update(i for i in range(3) if triplet[i] == target[i])
    return len(found) == 3
