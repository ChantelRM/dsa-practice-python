from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import ListNode



def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    Reverse a Linked List  [Easy]

    The problem
    -----------
    Reverse a singly linked list so that the last node becomes the first. Change
    the 'next' pointers; do not just rebuild the values into a new list.

    Parameters
    ----------
    head (Optional[ListNode]): the first node of the list, or None for an empty
        list.

    Returns
    -------
    Optional[ListNode]: the new first node of the reversed list.

    Examples
    --------
    Example 1
        Input:  head = [1, 2, 3, 4, 5]
        Output: [5, 4, 3, 2, 1]
    Example 2
        Input:  head = []
        Output: []

    Note: Linked lists are shown as Python lists to keep things short: [1, 2, 3] means 1 -> 2 -> 3.
          Your function really receives ListNode objects (see common/structures.py).

    Aim for
    -------
    O(n) time, O(1) space

    Hint
    ----
    Walk along the list with two pointers: 'prev' and 'cur'. At each step make
    cur.next point backwards. Save cur.next first or you will lose the rest of
    the list!
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
