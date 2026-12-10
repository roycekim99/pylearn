"""
Course Schedule II: worked solution

Idea: count how many prerequisites each course still needs. Take any course with
zero, and lower the count of every course that was waiting for it. If you run
out of courses to take before taking them all, there is a cycle.

Time: O(courses + pairs). Space: O(courses + pairs).

Usual mistake: with a depth-first search, using only one "visited" set, so a
course reached by two paths looks like a cycle.
"""


def find_order(num_courses: int, prerequisites: list[list[int]]) -> list[int]:
    needs = [0] * num_courses
    unlocks: list[list[int]] = [[] for _ in range(num_courses)]
    for course, before in prerequisites:
        unlocks[before].append(course)
        needs[course] += 1
    order = [c for c in range(num_courses) if needs[c] == 0]
    for course in order:            # the list grows while you walk it
        for nxt in unlocks[course]:
            needs[nxt] -= 1
            if needs[nxt] == 0:
                order.append(nxt)
    return order if len(order) == num_courses else []
