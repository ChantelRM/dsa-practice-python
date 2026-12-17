"""
Solution: Quick Sort  [Easy]

Approach
--------
Choose the middle element as pivot, partition into smaller/equal/bigger, and
recurse on the outer two parts.

Complexity: O(n log n) on average, O(n^2) in the worst case
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def quick_sort(nums: List[int]) -> List[int]:
    if len(nums) <= 1:
        return list(nums)
    pivot = nums[len(nums) // 2]
    smaller = [x for x in nums if x < pivot]
    equal = [x for x in nums if x == pivot]
    bigger = [x for x in nums if x > pivot]
    return quick_sort(smaller) + equal + quick_sort(bigger)
