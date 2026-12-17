"""
Solution: Optimize Water Distribution  [Hard]

Approach
--------
Virtual node 0 turns 'well or pipe' into one MST problem. Kruskal with
Union-Find solves it.

Complexity: O(E log E) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def min_cost_to_supply_water(n: int, wells: List[int], pipes: List[List[int]]) -> int:
    parent = list(range(n + 1))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    edges = [(wells[i - 1], 0, i) for i in range(1, n + 1)]  # wells = edges from the water source (node 0)
    edges += [(cost, a, b) for a, b, cost in pipes]
    edges.sort()
    total = 0
    for cost, a, b in edges:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb
            total += cost
    return total
