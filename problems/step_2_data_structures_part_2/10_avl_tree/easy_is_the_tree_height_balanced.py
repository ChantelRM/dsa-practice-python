from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import TreeNode



def is_balanced_tree(root: Optional[TreeNode]) -> bool:
    """
    Is the Tree Height-Balanced?  [Easy]

    The problem
    -----------
    An AVL tree must always stay 'height-balanced': for EVERY node, the heights
    of its left and right subtrees differ by at most 1.

    Check if a given binary tree is height-balanced. (Height = number of nodes
    on the longest path down.)

    Parameters
    ----------
    root (Optional[TreeNode]): the top of the tree, or None.

    Returns
    -------
    bool: True if every node is balanced. An empty tree is balanced.

    Examples
    --------
    Example 1
        Input:  root = [3, 9, 20, None, None, 15, 7]
        Output: True
    Example 2
        Input:  root = [1, 2, 2, 3, 3, None, None, 4, 4]
        Output: False

    Note: Binary trees are shown as level-order lists, where None means 'no child here'.
          Your function really receives TreeNode objects (see common/structures.py).

    Aim for
    -------
    O(n) time, O(h) space

    Hint
    ----
    Compute heights from the bottom up. If any node is unbalanced, you can stop
    and pass a special value (like -1) all the way up.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
