from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import ListNode



def remove_nth_from_end(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    """
    Remove Nth Node From End  [Medium]

    The problem
    -----------
    Remove the n-th node counting from the END of the list (n = 1 means the last
    node). Return the head of the new list.

    Try to do it in ONE pass over the list.

    Parameters
    ----------
    head (Optional[ListNode]): the first node of the list.
    n (int): which node from the end to remove (1 <= n <= length).

    Returns
    -------
    Optional[ListNode]: the head of the list after the removal.

    Examples
    --------
    Example 1
        Input:  head = [1, 2, 3, 4, 5], n = 2
        Output: [1, 2, 3, 5]
    Example 2
        Input:  head = [1], n = 1
        Output: []

    Note: Linked lists are shown as Python lists to keep things short: [1, 2, 3] means 1 -> 2 -> 3.
          Your function really receives ListNode objects (see common/structures.py).

    Aim for
    -------
    O(n) time, O(1) space

    Hint
    ----
    Use two pointers with a gap of n nodes between them. When the front pointer
    reaches the end, the back pointer is right before the node to delete. A
    dummy node at the start avoids special cases.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
