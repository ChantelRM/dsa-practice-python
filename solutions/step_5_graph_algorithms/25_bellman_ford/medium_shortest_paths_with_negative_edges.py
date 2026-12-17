"""
Solution: Shortest Paths With Negative Edges  [Medium]

Approach
--------
Bellman-Ford: n - 1 rounds of relaxing every edge, with an early exit when
nothing changes.

Complexity: O(V * E) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def shortest_with_negatives(n: int, edges: List[List[int]], source: int) -> List[Optional[int]]:
    dist = [None] * n
    dist[source] = 0
    for _ in range(n - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] is not None and (dist[v] is None or dist[u] + w < dist[v]):
                dist[v] = dist[u] + w
                changed = True
        if not changed:
            break
    return dist
