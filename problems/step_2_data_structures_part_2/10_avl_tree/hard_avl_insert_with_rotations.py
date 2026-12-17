from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import TreeNode



def avl_insert_all(values: List[int]) -> Optional[TreeNode]:
    """
    AVL Insert With Rotations  [Hard]

    The problem
    -----------
    Insert the values one by one, in the given order, into an AVL tree (a self-
    balancing binary search tree).

    After each insert, fix any node whose left and right heights differ by more
    than 1, using rotations (left, right, left-right or right-left). Ignore a
    value that is already in the tree.

    Parameters
    ----------
    values (List[int]): numbers to insert, in order.

    Returns
    -------
    Optional[TreeNode]: the root of the finished AVL tree (None if values is
    empty).

    Examples
    --------
    Example 1
        Input:  values = [1, 2, 3]
        Output: [2, 1, 3]
    Example 2
        Input:  values = [3, 2, 1]
        Output: [2, 1, 3]

    Note: Binary trees are shown as level-order lists, where None means 'no child here'.
          Your function really receives TreeNode objects (see common/structures.py).

    Aim for
    -------
    O(log n) per insert

    Hint
    ----
    Store a height on each node (Python lets you add `node.height`). After
    inserting into a child, recompute the height and check the balance (left
    height - right height). Four cases: LL, RR, LR, RL.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
