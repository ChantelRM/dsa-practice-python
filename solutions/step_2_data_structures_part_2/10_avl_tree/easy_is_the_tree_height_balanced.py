"""
Solution: Is the Tree Height-Balanced?  [Easy]

Approach
--------
Post-order recursion that returns the height, or -1 if a subtree is
unbalanced.

Complexity: O(n) time, O(h) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import TreeNode



def is_balanced_tree(root: Optional[TreeNode]) -> bool:
    def height(node):
        """Return the height, or -1 as soon as we find an unbalanced node."""
        if node is None:
            return 0
        left = height(node.left)
        if left == -1:
            return -1
        right = height(node.right)
        if right == -1 or abs(left - right) > 1:
            return -1
        return 1 + max(left, right)

    return height(root) != -1
