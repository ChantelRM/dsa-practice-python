from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import TreeNode



def sorted_array_to_bst(nums: List[int]) -> Optional[TreeNode]:
    """
    Sorted Array to Balanced BST  [Medium]

    The problem
    -----------
    Turn a sorted list into a binary search tree that is height-balanced.

    To make the answer the same for everyone, always pick the MIDDLE item as the
    root. If there are two middle items, pick the LEFT one: index (low + high)
    // 2. Then build the left subtree from the items before it and the right
    subtree from the items after it.

    Parameters
    ----------
    nums (List[int]): numbers sorted from small to big. It can be empty.

    Returns
    -------
    Optional[TreeNode]: the root of the new tree, or None for an empty list.

    Examples
    --------
    Example 1
        Input:  nums = [-10, -3, 0, 5, 9]
        Output: [0, -10, 5, None, -3, None, 9]
    Example 2
        Input:  nums = [1, 3]
        Output: [1, None, 3]

    Note: Binary trees are shown as level-order lists, where None means 'no child here'.
          Your function really receives TreeNode objects (see common/structures.py).

    Aim for
    -------
    O(n) time

    Hint
    ----
    Picking the middle as the root splits the numbers in two halves of almost
    equal size. Do the same again for each half (recursion).
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
