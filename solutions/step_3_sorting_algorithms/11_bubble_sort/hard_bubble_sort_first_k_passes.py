"""
Solution: Bubble Sort: First k Passes  [Hard]

Approach
--------
Bubble sort, but the outer loop stops after k passes.

Complexity: O(n * k) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def bubble_sort_k_passes(nums: List[int], k: int) -> List[int]:
    arr = list(nums)
    n = len(arr)
    for p in range(min(k, max(n - 1, 0))):
        swapped = False
        for i in range(n - 1 - p):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        if not swapped:
            break
    return arr
