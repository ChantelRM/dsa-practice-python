"""
Solution: Two Sum II (Sorted Input)  [Easy]

Approach
--------
Two pointers closing in on each other.

Complexity: O(n) time, O(1) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def two_sum_sorted(numbers: List[int], target: int) -> List[int]:
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]
        if total < target:
            left += 1    # we need a bigger sum
        else:
            right -= 1   # we need a smaller sum
    return []
