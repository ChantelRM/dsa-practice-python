"""
Solution: Connecting Cities With Minimum Cost  [Medium]

Approach
--------
Prim's algorithm from city 1; compare the number of visited cities with n at
the end.

Complexity: O(E log E) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def minimum_cost_connect(n: int, connections: List[List[int]]) -> int:
    import heapq

    graph = {i: [] for i in range(1, n + 1)}
    for a, b, cost in connections:
        graph[a].append((cost, b))
        graph[b].append((cost, a))
    visited = set()
    heap = [(0, 1)]
    total = 0
    while heap and len(visited) < n:
        cost, city = heapq.heappop(heap)
        if city in visited:
            continue
        visited.add(city)
        total += cost
        for edge in graph[city]:
            if edge[1] not in visited:
                heapq.heappush(heap, edge)
    return total if len(visited) == n else -1
