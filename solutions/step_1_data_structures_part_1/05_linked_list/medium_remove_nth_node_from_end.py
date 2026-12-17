"""
Solution: Remove Nth Node From End  [Medium]

Approach
--------
Two pointers: move 'fast' n steps ahead, then move both until fast is at the
last node. 'slow' now sits just before the node to remove.

Complexity: O(n) time, O(1) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import ListNode



def remove_nth_from_end(head: Optional[ListNode], n: int) -> Optional[ListNode]:
    dummy = ListNode(0, head)  # a fake node in front, so removing the head is not a special case
    fast = slow = dummy
    for _ in range(n):
        fast = fast.next
    while fast.next:
        fast = fast.next
        slow = slow.next
    slow.next = slow.next.next
    return dummy.next
