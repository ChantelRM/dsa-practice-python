"""
Solution: Reverse a Linked List  [Easy]

Approach
--------
Iterate once, flipping each node's next pointer to point at the previous
node.

Complexity: O(n) time, O(1) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import ListNode



def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
    prev = None
    cur = head
    while cur:
        nxt = cur.next   # remember the rest
        cur.next = prev  # flip the arrow
        prev = cur
        cur = nxt
    return prev
