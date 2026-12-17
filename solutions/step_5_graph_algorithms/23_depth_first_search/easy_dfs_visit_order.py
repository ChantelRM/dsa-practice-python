"""
Solution: DFS Visit Order  [Easy]

Approach
--------
Recursive DFS with a seen set; record the node when we first arrive.

Complexity: O(nodes + edges) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def dfs_order(graph: Dict[Any, List[Any]], start: Any) -> List[Any]:
    order = []
    seen = set()

    def visit(node):
        seen.add(node)
        order.append(node)
        for nxt in graph.get(node, []):
            if nxt not in seen:
                visit(nxt)

    visit(start)
    return order
