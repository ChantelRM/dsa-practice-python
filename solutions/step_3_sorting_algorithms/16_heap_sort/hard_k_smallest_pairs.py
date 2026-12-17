"""
Solution: K Smallest Pairs  [Hard]

Approach
--------
Best-first search with a min-heap of (sum, i, j). Pop the smallest and push
its right-hand neighbour.

Complexity: O(k log k) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def k_smallest_pairs(nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
    import heapq

    if not nums1 or not nums2:
        return []
    # start with the first partner for each number of nums1
    heap = [(nums1[i] + nums2[0], i, 0) for i in range(min(k, len(nums1)))]
    heapq.heapify(heap)
    result = []
    while heap and len(result) < k:
        _, i, j = heapq.heappop(heap)
        result.append([nums1[i], nums2[j]])
        if j + 1 < len(nums2):  # the next-best partner for the same nums1[i]
            heapq.heappush(heap, (nums1[i] + nums2[j + 1], i, j + 1))
    return result
