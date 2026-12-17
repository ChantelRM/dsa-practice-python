"""
Solution: Does a Path Exist?  [Easy]

Approach
--------
Build an adjacency list, then explore from the source with a stack, never
visiting a town twice.

Complexity: O(n + number of edges) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def valid_path(n: int, edges: List[List[int]], source: int, destination: int) -> bool:
    graph = {i: [] for i in range(n)}
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    seen = {source}
    stack = [source]
    while stack:
        town = stack.pop()
        if town == destination:
            return True
        for nxt in graph[town]:
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return False
