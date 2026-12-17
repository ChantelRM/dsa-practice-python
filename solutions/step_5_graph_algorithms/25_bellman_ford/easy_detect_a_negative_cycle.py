"""
Solution: Detect a Negative Cycle  [Easy]

Approach
--------
Bellman-Ford relaxation. Starting all distances at 0 makes it detect cycles
in every part of the graph.

Complexity: O(V * E) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def has_negative_cycle(n: int, edges: List[List[int]]) -> bool:
    dist = [0] * n  # start every node at 0, so cycles ANYWHERE in the graph are found
    for _ in range(n):
        changed = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            return False  # settled: no negative cycle
    return True  # still improving after n rounds: there must be one
