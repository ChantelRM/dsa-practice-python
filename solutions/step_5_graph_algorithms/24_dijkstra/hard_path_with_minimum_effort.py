"""
Solution: Path With Minimum Effort  [Hard]

Approach
--------
Dijkstra where the path cost is combined with max() instead of +.

Complexity: O(rows * cols * log(rows * cols)) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def minimum_effort_path(heights: List[List[int]]) -> int:
    import heapq

    rows, cols = len(heights), len(heights[0])
    best = [[float("inf")] * cols for _ in range(rows)]
    best[0][0] = 0
    heap = [(0, 0, 0)]  # (effort so far, row, col)
    while heap:
        effort, r, c = heapq.heappop(heap)
        if (r, c) == (rows - 1, cols - 1):
            return effort
        if effort > best[r][c]:
            continue
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                new_effort = max(effort, abs(heights[nr][nc] - heights[r][c]))
                if new_effort < best[nr][nc]:
                    best[nr][nc] = new_effort
                    heapq.heappush(heap, (new_effort, nr, nc))
    return 0
