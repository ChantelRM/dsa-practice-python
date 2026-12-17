"""
Solution: Selection Sort: Count the Swaps  [Medium]

Approach
--------
Selection sort with a counter that goes up only when smallest != i.

Complexity: O(n^2) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def selection_sort_swaps(nums: List[int]) -> int:
    arr = list(nums)
    swaps = 0
    for i in range(len(arr)):
        smallest = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[smallest]:  # strict '<' keeps the FIRST smallest
                smallest = j
        if smallest != i:
            arr[i], arr[smallest] = arr[smallest], arr[i]
            swaps += 1
    return swaps
