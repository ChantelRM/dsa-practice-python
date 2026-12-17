"""
Solution: Parallel Courses  [Medium]

Approach
--------
Level-by-level topological sort. Each level is one semester.

Complexity: O(V + E) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def minimum_semesters(n: int, relations: List[List[int]]) -> int:
    after = {i: [] for i in range(1, n + 1)}
    indegree = {i: 0 for i in range(1, n + 1)}
    for a, b in relations:
        after[a].append(b)
        indegree[b] += 1
    current = [i for i in range(1, n + 1) if indegree[i] == 0]
    semesters = 0
    done = 0
    while current:
        semesters += 1
        next_round = []
        for course in current:
            done += 1
            for nxt in after[course]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    next_round.append(nxt)
        current = next_round
    return semesters if done == n else -1
