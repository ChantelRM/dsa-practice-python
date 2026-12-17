from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import ListNode



def merge_k_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    """
    Merge k Sorted Lists  [Hard]

    The problem
    -----------
    You get several linked lists. Each one is already sorted from small to big.

    Merge them all into ONE sorted linked list.

    Parameters
    ----------
    lists (List[Optional[ListNode]]): the heads of the sorted lists. Some may be
        None (empty).

    Returns
    -------
    Optional[ListNode]: the head of the merged sorted list, or None if
    everything was empty.

    Examples
    --------
    Example 1
        Input:  lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
        Output: [1, 1, 2, 3, 4, 4, 5, 6]
    Example 2
        Input:  lists = []
        Output: []

    Note: Linked lists are shown as Python lists to keep things short: [1, 2, 3] means 1 -> 2 -> 3.
          Your function really receives ListNode objects (see common/structures.py).

    Aim for
    -------
    O(N log k) time where N is the total number of nodes and k the number of lists

    Hint
    ----
    At any moment the next node of the answer is the smallest among the CURRENT
    heads of all lists. A min-heap finds that smallest quickly.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
