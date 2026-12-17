"""
Solution: Redundant Connection  [Easy]

Approach
--------
Union-Find. An edge joining two nodes that already share a root creates the
cycle.

Complexity: O(E * alpha(n)), practically O(E)
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def find_redundant_connection(edges: List[List[int]]) -> List[int]:
    n = len(edges) + 1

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

    for a, b in edges:
        if not union(a, b):  # they are already connected, so this edge closes a loop
            return [a, b]
    return []
