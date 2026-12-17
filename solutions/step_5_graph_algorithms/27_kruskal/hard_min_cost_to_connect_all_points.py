"""
Solution: Min Cost to Connect All Points  [Hard]

Approach
--------
Create an edge for every pair of points with its Manhattan distance, sort,
and run Kruskal with Union-Find.

Complexity: O(n^2 log n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def min_cost_connect_points(points: List[List[int]]) -> int:
    n = len(points)
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            cost = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
            edges.append((cost, i, j))
    edges.sort()
    total = 0
    for cost, i, j in edges:
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[ri] = rj
            total += cost
    return total
