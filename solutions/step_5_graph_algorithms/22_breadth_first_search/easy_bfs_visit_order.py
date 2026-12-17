"""
Solution: BFS Visit Order  [Easy]

Approach
--------
Standard BFS with a queue and a seen set.

Complexity: O(nodes + edges) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def bfs_order(graph: Dict[Any, List[Any]], start: Any) -> List[Any]:
    from collections import deque

    order = []
    seen = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph.get(node, []):
            if nxt not in seen:
                seen.add(nxt)  # mark when we ADD to the queue, so it is never queued twice
                queue.append(nxt)
    return order
