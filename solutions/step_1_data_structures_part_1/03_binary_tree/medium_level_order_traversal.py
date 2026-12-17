"""
Solution: Level Order Traversal  [Medium]

Approach
--------
Breadth-first search with a queue, processing exactly len(queue) nodes per
round to make one level.

Complexity: O(n) time, O(n) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import TreeNode



def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    from collections import deque

    if root is None:
        return []
    result = []
    queue = deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):  # exactly the nodes of this level
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result
