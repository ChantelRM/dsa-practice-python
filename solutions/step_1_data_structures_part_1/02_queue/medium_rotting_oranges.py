"""
Solution: Rotting Oranges  [Medium]

Approach
--------
Multi-source breadth-first search. All rotten oranges start in the queue at
minute 0. Each time we spread rot to a neighbour, that neighbour goes in the
queue with minute+1.

Complexity: O(rows * cols) time and space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def minutes_to_rot(grid: List[List[int]]) -> int:
    from collections import deque

    grid = [row[:] for row in grid]  # do not change the caller's grid
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    fresh = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c, 0))
            elif grid[r][c] == 1:
                fresh += 1
    minutes = 0
    while queue:
        r, c, m = queue.popleft()
        minutes = m
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                grid[nr][nc] = 2
                fresh -= 1
                queue.append((nr, nc, m + 1))
    return minutes if fresh == 0 else -1
