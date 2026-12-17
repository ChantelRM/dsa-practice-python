"""
Solution: Relative Sort  [Medium]

Approach
--------
Counting: tally arr1, emit by arr2's order, then emit remaining numbers
sorted.

Complexity: O(n + m) time plus sorting the leftovers
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def relative_sort(arr1: List[int], arr2: List[int]) -> List[int]:
    counts = {}
    for x in arr1:
        counts[x] = counts.get(x, 0) + 1
    out = []
    for x in arr2:
        out.extend([x] * counts.pop(x, 0))
    for x in sorted(counts):  # the leftovers, in ascending order
        out.extend([x] * counts[x])
    return out
