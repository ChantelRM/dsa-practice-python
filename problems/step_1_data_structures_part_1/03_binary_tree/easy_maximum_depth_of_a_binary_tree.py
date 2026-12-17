from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import TreeNode



def max_depth(root: Optional[TreeNode]) -> int:
    """
    Maximum Depth of a Binary Tree  [Easy]

    The problem
    -----------
    The depth of a binary tree is the number of nodes on the longest path from
    the root down to a leaf (a node with no children).

    Parameters
    ----------
    root (Optional[TreeNode]): the top node of the tree, or None for an empty
        tree.

    Returns
    -------
    int: the depth. An empty tree has depth 0.

    Examples
    --------
    Example 1
        Input:  root = [3, 9, 20, None, None, 15, 7]
        Output: 3
    Example 2
        Input:  root = []
        Output: 0

    Note: Binary trees are shown as level-order lists, where None means 'no child here'.
          Your function really receives TreeNode objects (see common/structures.py).

    Aim for
    -------
    O(n) time, O(h) space where h is the tree height

    Hint
    ----
    The depth of a tree is 1 + the depth of the deeper child. An empty tree has
    depth 0, which is your base case.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
