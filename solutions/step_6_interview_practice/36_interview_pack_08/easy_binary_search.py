"""
Solution: Binary Search  [Easy]

Approach
--------
Classic binary search.

Complexity: O(log n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def binary_search(nums: List[int], target: int) -> int:
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1   # target must be on the right
        else:
            hi = mid - 1   # target must be on the left
    return -1
