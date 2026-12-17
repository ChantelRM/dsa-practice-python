"""
Solution: Topological Order  [Easy]

Approach
--------
Kahn's algorithm with a min-heap for the ready tasks. If we finish with
fewer than n tasks, there was a cycle.

Complexity: O((V + E) log V) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def topo_sort(n: int, edges: List[List[int]]) -> List[int]:
    import heapq

    after = {i: [] for i in range(n)}
    indegree = [0] * n  # how many tasks must be done before each task
    for a, b in edges:
        after[a].append(b)
        indegree[b] += 1
    ready = [i for i in range(n) if indegree[i] == 0]
    heapq.heapify(ready)  # smallest number first
    order = []
    while ready:
        node = heapq.heappop(ready)
        order.append(node)
        for nxt in after[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                heapq.heappush(ready, nxt)
    return order if len(order) == n else []
