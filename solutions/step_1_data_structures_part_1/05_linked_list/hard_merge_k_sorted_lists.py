"""
Solution: Merge k Sorted Lists  [Hard]

Approach
--------
Put each list's head in a min-heap. Repeatedly pop the smallest, attach it
to the answer, and push that node's successor.

Complexity: O(N log k) time where N is the total number of nodes and k the number of lists
"""

from typing import Any, Dict, List, Optional, Set, Tuple
from common.structures import ListNode



def merge_k_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    import heapq

    heap = []
    for i, node in enumerate(lists):
        if node:
            heap.append((node.val, i, node))  # i breaks ties so nodes are never compared
    heapq.heapify(heap)
    dummy = tail = ListNode()
    while heap:
        _, i, node = heapq.heappop(heap)
        tail.next = node
        tail = node
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next
