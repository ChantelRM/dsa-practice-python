"""
Solution: Course Schedule (Can You Finish?)  [Medium]

Approach
--------
DFS cycle detection with three states per node.

Complexity: O(courses + prerequisites) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def can_finish(num_courses: int, prerequisites: List[List[int]]) -> bool:
    graph = {i: [] for i in range(num_courses)}
    for course, first in prerequisites:
        graph[first].append(course)
    state = [0] * num_courses  # 0 = not visited, 1 = on the current path, 2 = finished

    def has_cycle(node):
        if state[node] == 1:   # we came back to a node on our own path: a circle!
            return True
        if state[node] == 2:
            return False
        state[node] = 1
        for nxt in graph[node]:
            if has_cycle(nxt):
                return True
        state[node] = 2
        return False

    return not any(has_cycle(i) for i in range(num_courses))
