"""
Solution: Last Stone Weight  [Easy]

Approach
--------
A max-heap (simulated with negatives). Pop two, push back the difference if
it is not zero.

Complexity: O(n log n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def last_stone_weight(stones: List[int]) -> int:
    import heapq

    heap = [-s for s in stones]  # Python's heap is a MIN-heap, so store negatives
    heapq.heapify(heap)
    while len(heap) > 1:
        first = -heapq.heappop(heap)
        second = -heapq.heappop(heap)
        if first != second:
            heapq.heappush(heap, -(first - second))
    return -heap[0] if heap else 0
