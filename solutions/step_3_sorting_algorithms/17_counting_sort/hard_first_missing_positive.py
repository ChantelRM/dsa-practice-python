"""
Solution: First Missing Positive  [Hard]

Approach
--------
Cyclic placement (a counting-sort idea): put each x in 1..n at index x-1.
Scan for the first index i where arr[i] != i+1.

Complexity: O(n) time, O(1) extra space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def first_missing_positive(nums: List[int]) -> int:
    arr = list(nums)
    n = len(arr)
    for i in range(n):
        # keep swapping until arr[i] is out of range or already sitting in its home
        while 1 <= arr[i] <= n and arr[arr[i] - 1] != arr[i]:
            j = arr[i] - 1
            arr[i], arr[j] = arr[j], arr[i]
    for i in range(n):
        if arr[i] != i + 1:
            return i + 1
    return n + 1
