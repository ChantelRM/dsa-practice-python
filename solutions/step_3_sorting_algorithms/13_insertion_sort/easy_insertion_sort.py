"""
Solution: Insertion Sort  [Easy]

Approach
--------
Grow a sorted section on the left. Each new number is shifted left past
bigger numbers into its place.

Complexity: O(n^2) worst case, O(n) when nearly sorted
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def insertion_sort(nums: List[int]) -> List[int]:
    arr = list(nums)
    for i in range(1, len(arr)):
        current = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > current:
            arr[j + 1] = arr[j]  # shift the bigger number right
            j -= 1
        arr[j + 1] = current
    return arr
