"""
Solution: Maximum Depth of a Binary Tree  [Easy]

Approach
--------
Recursion: depth(node) = 1 + max(depth(left), depth(right)).

Complexity: O(n) time, O(h) space where h is the tree height
"""

from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import TreeNode



def max_depth(root: Optional[TreeNode]) -> int:
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
