"""
Solution: Bubble Sort  [Easy]

Approach
--------
Repeatedly swap out-of-order neighbours. After each pass the largest
remaining number is in its final place. Stop early if a pass makes no swaps.

Complexity: O(n^2) time worst case, O(n) if already sorted, O(1) extra space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def bubble_sort(nums: List[int]) -> List[int]:
    arr = list(nums)
    for end in range(len(arr) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        if not swapped:  # nothing moved, so the list is already sorted
            break
    return arr
