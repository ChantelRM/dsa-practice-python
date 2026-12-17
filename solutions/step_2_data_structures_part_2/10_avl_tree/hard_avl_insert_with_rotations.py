"""
Solution: AVL Insert With Rotations  [Hard]

Approach
--------
Normal BST insert, then on the way back up update heights and rotate when
the balance is above 1 or below -1.

Complexity: O(log n) per insert
"""

from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import TreeNode



def avl_insert_all(values: List[int]) -> Optional[TreeNode]:
    def h(n):
        return n.height if n else 0

    def update(n):
        n.height = 1 + max(h(n.left), h(n.right))

    def balance(n):
        return h(n.left) - h(n.right)

    def rotate_right(y):
        x = y.left
        y.left = x.right
        x.right = y
        update(y)
        update(x)
        return x

    def rotate_left(x):
        y = x.right
        x.right = y.left
        y.left = x
        update(x)
        update(y)
        return y

    def insert(node, v):
        if node is None:
            leaf = TreeNode(v)
            leaf.height = 1
            return leaf
        if v < node.val:
            node.left = insert(node.left, v)
        elif v > node.val:
            node.right = insert(node.right, v)
        else:
            return node  # duplicate: ignore
        update(node)
        b = balance(node)
        if b > 1:                              # left side too tall
            if balance(node.left) < 0:         # left-right case
                node.left = rotate_left(node.left)
            return rotate_right(node)
        if b < -1:                             # right side too tall
            if balance(node.right) > 0:        # right-left case
                node.right = rotate_right(node.right)
            return rotate_left(node)
        return node

    root = None
    for v in values:
        root = insert(root, v)
    return root
