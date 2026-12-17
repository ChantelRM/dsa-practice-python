from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import ListNode



def insertion_sort_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    Insertion Sort a Linked List  [Medium]

    The problem
    -----------
    Sort a singly linked list from smallest to biggest using insertion sort:
    take the nodes one at a time and insert each into the right place of a new
    sorted list. Re-use the nodes (change pointers) instead of copying values.

    Parameters
    ----------
    head (Optional[ListNode]): the first node, or None.

    Returns
    -------
    Optional[ListNode]: the head of the sorted list.

    Examples
    --------
    Example 1
        Input:  head = [4, 2, 1, 3]
        Output: [1, 2, 3, 4]
    Example 2
        Input:  head = [-1, 5, 3, 4, 0]
        Output: [-1, 0, 3, 4, 5]

    Note: Linked lists are shown as Python lists to keep things short: [1, 2, 3] means 1 -> 2 -> 3.
          Your function really receives ListNode objects (see common/structures.py).

    Aim for
    -------
    O(n^2) time, O(1) space

    Hint
    ----
    Keep a dummy node at the start of the sorted result. For each node, walk the
    sorted list from the dummy until you find the spot, then link it in.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
