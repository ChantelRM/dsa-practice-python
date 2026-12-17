"""
Solution: Count the Swaps  [Medium]

Approach
--------
Run normal bubble sort and count every swap.

Complexity: O(n^2) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def bubble_sort_swaps(nums: List[int]) -> int:
    arr = list(nums)
    swaps = 0
    for end in range(len(arr) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swaps += 1
                swapped = True
        if not swapped:
            break
    return swaps
