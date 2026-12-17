"""
Solution: K Smallest Numbers  [Medium]

Approach
--------
Heapify the list and pop the smallest k times.

Complexity: O(n + k log n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def k_smallest(nums: List[int], k: int) -> List[int]:
    import heapq

    heap = list(nums)
    heapq.heapify(heap)
    return [heapq.heappop(heap) for _ in range(k)]
