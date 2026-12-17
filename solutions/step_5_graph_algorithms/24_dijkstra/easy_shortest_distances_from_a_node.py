"""
Solution: Shortest Distances From a Node  [Easy]

Approach
--------
Dijkstra with a min-heap. The first time a town is popped, its distance is
the shortest.

Complexity: O((V + E) log V) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def shortest_distances(graph: Dict[int, List[Tuple[int, int]]], source: int) -> Dict[int, int]:
    import heapq

    dist = {}
    heap = [(0, source)]  # (distance so far, town)
    while heap:
        d, town = heapq.heappop(heap)
        if town in dist:  # we already found a shorter way here
            continue
        dist[town] = d
        for nxt, w in graph.get(town, []):
            if nxt not in dist:
                heapq.heappush(heap, (d + w, nxt))
    return dist
