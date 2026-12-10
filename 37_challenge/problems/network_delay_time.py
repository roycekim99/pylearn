"""
Network Delay Time (LeetCode 743)
Pattern: Advanced graphs

A network has `n` machines numbered 1 to n. Each entry [u, v, w] in `times` is a
one-way link: a message from u arrives at v after w time units. You send a
message from machine `k`, and every machine passes it on at once. Return the
time at which the last machine receives it, or -1 if some machine never does.

Examples:
    times = [[1,2,4], [1,3,1], [3,2,1]], n = 3, k = 1  ->  2
    times = [[1,2,1]], n = 2, k = 2                    ->  -1

Constraints:
    1 <= k <= n <= 100
    1 <= len(times) <= 6000
    u != v, 0 <= w <= 100, each (u, v) pair appears once
"""
from toolkit import check, check_fast, run_problem, todo


# --- YOUR CODE -------------------------------------------------------------

def network_delay_time(times: list[list[int]], n: int, k: int) -> int:
    todo()


# --- CHECKS (read, don't edit) ---------------------------------------------

def tests(solve):
    def run(times, n, k):
        return solve([list(t) for t in times], n, k)

    check("example: two hops beat one link", run, 2, [[1, 2, 4], [1, 3, 1], [3, 2, 1]], 3, 1)
    check("example: links are one way", run, -1, [[1, 2, 1]], 2, 2)
    check("one machine unreached", run, -1, [[1, 2, 5]], 3, 1)
    check("start is not machine 1", run, 7, [[2, 1, 3], [2, 3, 7]], 3, 2)
    check("zero delay links", run, 0, [[1, 2, 0], [2, 3, 0]], 3, 1)
    check("the answer is the slowest arrival, not the sum", run, 9,
          [[1, 2, 9], [1, 3, 4], [1, 4, 2]], 4, 1)
    check("a loop back to the start", run, 2, [[1, 2, 1], [2, 1, 1], [2, 3, 1]], 3, 1)
    dense = [[i, j, (j - i) * 2 - 1] for i in range(1, 41) for j in range(40, i, -1)]
    check_fast("40 machines with many routes", run, 39, dense, 40, 1)


run_problem(tests, network_delay_time)
