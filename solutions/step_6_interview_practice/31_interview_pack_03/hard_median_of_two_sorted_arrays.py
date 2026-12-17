"""
Solution: Median of Two Sorted Arrays  [Hard]

Approach
--------
Binary search on the cut position in the shorter list; the cut in the longer
list follows from it.

Complexity: O(log(min(n, m))) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def find_median_sorted_arrays(nums1: List[int], nums2: List[int]) -> float:
    a, b = nums1, nums2
    if len(a) > len(b):
        a, b = b, a  # binary search on the shorter list
    m, n = len(a), len(b)
    half = (m + n + 1) // 2
    lo, hi = 0, m
    while lo <= hi:
        i = (lo + hi) // 2  # how many items we take from a for the LEFT half
        j = half - i        # ... and from b
        a_left = a[i - 1] if i > 0 else float("-inf")
        a_right = a[i] if i < m else float("inf")
        b_left = b[j - 1] if j > 0 else float("-inf")
        b_right = b[j] if j < n else float("inf")
        if a_left > b_right:
            hi = i - 1
        elif b_left > a_right:
            lo = i + 1
        else:  # perfect split: everything on the left <= everything on the right
            if (m + n) % 2:
                return float(max(a_left, b_left))
            return (max(a_left, b_left) + min(a_right, b_right)) / 2
