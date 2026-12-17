from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import TreeNode



def max_path_sum(root: Optional[TreeNode]) -> int:
    """
    Binary Tree Maximum Path Sum  [Hard]

    The problem
    -----------
    A 'path' is any chain of connected nodes that goes up and down the tree. It
    can start and end at ANY node and does not need to pass through the root.
    Each node may be used at most once.

    The 'path sum' is the total of the values on the path. Values can be
    negative.

    Find the biggest path sum in the tree.

    Parameters
    ----------
    root (Optional[TreeNode]): the top node of a NON-empty tree.

    Returns
    -------
    int: the maximum path sum.

    Examples
    --------
    Example 1
        Input:  root = [1, 2, 3]
        Output: 6
    Example 2
        Input:  root = [-10, 9, 20, None, None, 15, 7]
        Output: 42

    Note: Binary trees are shown as level-order lists, where None means 'no child here'.
          Your function really receives TreeNode objects (see common/structures.py).

    Aim for
    -------
    O(n) time, O(h) space

    Hint
    ----
    For each node, ask two things: (1) the best path bending AT this node (left
    + node + right), and (2) the best single branch to hand UP to the parent.
    Ignore branches with negative sums.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
