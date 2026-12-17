"""
Solution: Merge Sort  [Medium]

Approach
--------
Recursively split, then merge sorted halves. The list is halved log n times
and each level does n work.

Complexity: O(n log n) time, O(n) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def merge_sort(nums: List[int]) -> List[int]:
    if len(nums) <= 1:
        return list(nums)
    mid = len(nums) // 2
    left = merge_sort(nums[:mid])
    right = merge_sort(nums[mid:])
    i = j = 0
    out = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:  # '<=' keeps equal numbers in their original order (stable)
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out
