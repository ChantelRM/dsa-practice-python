"""
Solution: Insertion Sort a Linked List  [Medium]

Approach
--------
Detach each node from the input and insert it into a growing sorted list
using a dummy head.

Complexity: O(n^2) time, O(1) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import ListNode



def insertion_sort_list(head: Optional[ListNode]) -> Optional[ListNode]:
    dummy = ListNode(0)  # head of the sorted list
    cur = head
    while cur:
        nxt = cur.next
        prev = dummy
        while prev.next and prev.next.val <= cur.val:  # find where cur belongs
            prev = prev.next
        cur.next = prev.next
        prev.next = cur
        cur = nxt
    return dummy.next
