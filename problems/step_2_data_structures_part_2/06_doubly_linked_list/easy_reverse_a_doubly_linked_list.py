from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import DoublyNode



def reverse_doubly(head: Optional[DoublyNode]) -> Optional[DoublyNode]:
    """
    Reverse a Doubly Linked List  [Easy]

    The problem
    -----------
    In a doubly linked list every node points to the NEXT node and to the
    PREVIOUS node.

    Reverse the list so the last node becomes the first. Both the 'next' and
    'prev' pointers must be correct afterwards.

    Parameters
    ----------
    head (Optional[DoublyNode]): the first node, or None for an empty list.

    Returns
    -------
    Optional[DoublyNode]: the new first node.

    Examples
    --------
    Example 1
        Input:  head = [1, 2, 3]
        Output: [3, 2, 1]
    Example 2
        Input:  head = []
        Output: []

    Note: Doubly linked lists are shown as Python lists: [1, 2, 3] means 1 <-> 2 <-> 3.
          Your function really receives DoublyNode objects (see common/structures.py).

    Aim for
    -------
    O(n) time, O(1) space

    Hint
    ----
    For every node, swap its prev and next. Careful: after swapping, the node
    that used to be 'next' is now reached through 'prev'.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
