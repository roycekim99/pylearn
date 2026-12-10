"""
Course Schedule: worked solution

Idea: you can finish everything exactly when the prerequisites have no loop.
Count how many unmet prerequisites each course has. Take any course with zero,
then lower the count of the courses that were waiting for it. If you can take
all of them this way, there is no loop.

Time: O(courses + pairs). Space: O(courses + pairs).

Usual mistake: a recursive search that treats any course seen before as a loop.
Only a course on the current path closes a loop. Long chains also pass Python's
recursion limit, which this version avoids.
"""


def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    unlocks: list[list[int]] = [[] for _ in range(num_courses)]
    waiting = [0] * num_courses
    for course, needed in prerequisites:
        unlocks[needed].append(course)
        waiting[course] += 1
    ready = [c for c in range(num_courses) if waiting[c] == 0]
    for done in ready:                      # the list grows while you walk it
        for course in unlocks[done]:
            waiting[course] -= 1
            if waiting[course] == 0:
                ready.append(course)
    return len(ready) == num_courses
