from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import TreeNode



def level_order(root: Optional[TreeNode]) -> List[List[int]]:
    """
    Level Order Traversal  [Medium]

    The problem
    -----------
    Visit a binary tree level by level, from top to bottom, and from left to
    right inside each level.

    Parameters
    ----------
    root (Optional[TreeNode]): the top node of the tree, or None.

    Returns
    -------
    List[List[int]]: one list per level, holding that level's values from left
    to right. Empty tree -> [].

    Examples
    --------
    Example 1
        Input:  root = [3, 9, 20, None, None, 15, 7]
        Output: [[3], [9, 20], [15, 7]]
    Example 2
        Input:  root = []
        Output: []

    Note: Binary trees are shown as level-order lists, where None means 'no child here'.
          Your function really receives TreeNode objects (see common/structures.py).

    Aim for
    -------
    O(n) time, O(n) space

    Hint
    ----
    Use a queue. Before you process a level, note how many nodes are in the
    queue: that is the size of the level.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
