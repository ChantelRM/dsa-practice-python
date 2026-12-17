"""
Solution: Prim's MST From a Matrix  [Easy]

Approach
--------
Prim's algorithm: grow the tree one cheapest edge at a time using a min-
heap.

Complexity: O(n^2 log n) with a matrix
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def prim_matrix(matrix: List[List[int]]) -> int:
    import heapq

    n = len(matrix)
    if n == 0:
        return 0
    visited = [False] * n
    heap = [(0, 0)]  # (cost to reach the node, node)
    total = 0
    while heap:
        cost, node = heapq.heappop(heap)
        if visited[node]:
            continue
        visited[node] = True
        total += cost
        for nxt in range(n):
            w = matrix[node][nxt]
            if w and not visited[nxt]:
                heapq.heappush(heap, (w, nxt))
    return total
