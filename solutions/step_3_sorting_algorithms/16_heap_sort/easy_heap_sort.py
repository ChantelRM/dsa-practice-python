"""
Solution: Heap Sort  [Easy]

Approach
--------
Heapify in O(n), then pop the minimum n times at O(log n) each.

Complexity: O(n log n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def heap_sort(nums: List[int]) -> List[int]:
    import heapq

    heap = list(nums)
    heapq.heapify(heap)
    return [heapq.heappop(heap) for _ in range(len(heap))]
