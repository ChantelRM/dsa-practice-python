"""
Solution: Binary Tree Maximum Path Sum  [Hard]

Approach
--------
Post-order recursion. Each node returns its best downward chain. While doing
so we update a global best with left + node + right.

Complexity: O(n) time, O(h) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import TreeNode



def max_path_sum(root: Optional[TreeNode]) -> int:
    best = float("-inf")

    def gain(node):
        """Best sum of a path that starts at `node` and only goes DOWN."""
        nonlocal best
        if node is None:
            return 0
        left = max(gain(node.left), 0)    # ignore a branch if it only makes things worse
        right = max(gain(node.right), 0)
        best = max(best, node.val + left + right)  # path that bends at this node
        return node.val + max(left, right)         # path that can still continue upward

    gain(root)
    return best
