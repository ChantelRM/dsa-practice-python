"""
Solution: Selection Sort  [Easy]

Approach
--------
Repeatedly find the minimum of the unsorted part and swap it to the front of
that part.

Complexity: O(n^2) time (always), O(1) extra space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def selection_sort(nums: List[int]) -> List[int]:
    arr = list(nums)
    for i in range(len(arr)):
        smallest = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[smallest]:
                smallest = j
        arr[i], arr[smallest] = arr[smallest], arr[i]
    return arr
