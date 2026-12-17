"""
Solution: Find Median From Data Stream  [Hard]

Approach
--------
Two heaps: a max-heap for the lower half and a min-heap for the upper half.
The median sits at the tops.

Complexity: add_num O(log n), find_median O(1)
"""

from typing import Any, Dict, List, Optional, Set, Tuple



import heapq


class MedianFinder:
    def __init__(self):
        self.low = []   # max-heap (stored as negatives): the smaller half
        self.high = []  # min-heap: the bigger half

    def add_num(self, num: int) -> None:
        heapq.heappush(self.low, -num)
        heapq.heappush(self.high, -heapq.heappop(self.low))  # the biggest of 'low' moves to 'high'
        if len(self.high) > len(self.low):                   # keep 'low' equal or one bigger
            heapq.heappush(self.low, -heapq.heappop(self.high))

    def find_median(self) -> float:
        if len(self.low) > len(self.high):
            return float(-self.low[0])
        return (-self.low[0] + self.high[0]) / 2
