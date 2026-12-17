"""
Solution: Reverse a Doubly Linked List  [Easy]

Approach
--------
Visit each node once and swap its two pointers. The last node visited is the
new head.

Complexity: O(n) time, O(1) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import DoublyNode



def reverse_doubly(head: Optional[DoublyNode]) -> Optional[DoublyNode]:
    cur = head
    new_head = None
    while cur:
        cur.prev, cur.next = cur.next, cur.prev  # swap the two pointers
        new_head = cur
        cur = cur.prev  # 'prev' now holds the old 'next'
    return new_head
