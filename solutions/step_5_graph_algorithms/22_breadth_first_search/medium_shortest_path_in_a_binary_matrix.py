"""
Solution: Shortest Path in a Binary Matrix  [Medium]

Approach
--------
BFS over cells with 8 neighbours. The first time we reach the bottom-right
cell is the shortest way.

Complexity: O(n^2) time and space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def shortest_path_binary_matrix(grid: List[List[int]]) -> int:
    from collections import deque

    n = len(grid)
    if n == 0 or grid[0][0] == 1 or grid[n - 1][n - 1] == 1:
        return -1
    queue = deque([(0, 0, 1)])
    seen = {(0, 0)}
    while queue:
        r, c, dist = queue.popleft()
        if (r, c) == (n - 1, n - 1):
            return dist
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nr, nc = r + dr, c + dc
                if (0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0 and (nr, nc) not in seen):
                    seen.add((nr, nc))
                    queue.append((nr, nc, dist + 1))
    return -1
