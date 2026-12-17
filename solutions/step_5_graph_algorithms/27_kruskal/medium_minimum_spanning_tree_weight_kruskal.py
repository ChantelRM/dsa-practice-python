"""
Solution: Minimum Spanning Tree Weight (Kruskal)  [Medium]

Approach
--------
Kruskal's greedy algorithm with Union-Find.

Complexity: O(E log E) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def kruskal_mst_weight(n: int, edges: List[List[int]]) -> int:
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path compression
            x = parent[x]
        return x

    def union(a, b):
        """Join the groups of a and b. Return False if they were already joined."""
        ra, rb = find(a), find(b)
        if ra == rb:
            return False
        parent[ra] = rb
        return True

    total = 0
    used = 0
    for a, b, w in sorted(edges, key=lambda e: e[2]):
        if union(a, b):
            total += w
            used += 1
    return total if used == n - 1 else -1
