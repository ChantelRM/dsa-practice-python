"""
Solution: Count Inversions  [Hard]

Approach
--------
Merge sort that also counts: each time a right item jumps ahead of the
remaining left items, add the number of remaining left items.

Complexity: O(n log n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def count_inversions(nums: List[int]) -> int:
    def sort_and_count(a):
        if len(a) <= 1:
            return a, 0
        mid = len(a) // 2
        left, c_left = sort_and_count(a[:mid])
        right, c_right = sort_and_count(a[mid:])
        merged = []
        i = j = 0
        count = c_left + c_right
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1
                count += len(left) - i  # right[j] is smaller than ALL remaining left numbers
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged, count

    return sort_and_count(list(nums))[1]
