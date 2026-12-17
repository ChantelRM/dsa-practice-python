"""
Solution: Sorted Array to Balanced BST  [Medium]

Approach
--------
Recursively choose the middle element as the root of each sub-range.

Complexity: O(n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import TreeNode



def sorted_array_to_bst(nums: List[int]) -> Optional[TreeNode]:
    def build(lo, hi):
        if lo > hi:
            return None
        mid = (lo + hi) // 2
        node = TreeNode(nums[mid])
        node.left = build(lo, mid - 1)
        node.right = build(mid + 1, hi)
        return node

    return build(0, len(nums) - 1)
