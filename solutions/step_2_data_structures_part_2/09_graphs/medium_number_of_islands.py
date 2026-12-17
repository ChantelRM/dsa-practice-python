"""
Solution: Number of Islands  [Medium]

Approach
--------
Scan the grid. Each unvisited land cell starts a new island; a flood fill
marks all connected land as visited.

Complexity: O(rows * cols) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def num_islands(grid: List[List[int]]) -> int:
    if not grid:
        return 0
    grid = [row[:] for row in grid]  # do not change the caller's grid
    rows, cols = len(grid), len(grid[0])

    def sink(r, c):
        stack = [(r, c)]
        grid[r][c] = 0
        while stack:
            x, y = stack.pop()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 1:
                    grid[nx][ny] = 0
                    stack.append((nx, ny))

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                count += 1
                sink(r, c)
    return count
