"""
Solution: Network Delay Time  [Medium]

Approach
--------
Dijkstra from k, then take the maximum distance.

Complexity: O((V + E) log V) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def network_delay_time(times: List[List[int]], n: int, k: int) -> int:
    import heapq

    graph = {i: [] for i in range(1, n + 1)}
    for u, v, w in times:
        graph[u].append((v, w))
    dist = {}
    heap = [(0, k)]
    while heap:
        d, node = heapq.heappop(heap)
        if node in dist:
            continue
        dist[node] = d
        for nxt, w in graph[node]:
            if nxt not in dist:
                heapq.heappush(heap, (d + w, nxt))
    return max(dist.values()) if len(dist) == n else -1
