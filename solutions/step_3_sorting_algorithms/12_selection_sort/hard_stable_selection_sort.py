"""
Solution: Stable Selection Sort  [Hard]

Approach
--------
Pick the first minimum (strict <), then pop it and insert it at position i.
Other items keep their relative order, so the sort is stable.

Complexity: O(n^2) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def stable_selection_sort(records: List[Tuple[int, str]]) -> List[Tuple[int, str]]:
    arr = list(records)
    for i in range(len(arr)):
        smallest = i
        for j in range(i + 1, len(arr)):
            if arr[j][0] < arr[smallest][0]:  # strict: the FIRST of equal keys stays chosen
                smallest = j
        item = arr.pop(smallest)  # take it out ...
        arr.insert(i, item)       # ... and slide it in, shifting the others right
    return arr
