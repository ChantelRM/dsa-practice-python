"""
Solution: Merge Two Sorted Lists  [Easy]

Approach
--------
Two pointers walking forward. Always take the smaller front item.

Complexity: O(len(a) + len(b)) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def merge_sorted(a: List[int], b: List[int]) -> List[int]:
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i])
            i += 1
        else:
            out.append(b[j])
            j += 1
    out.extend(a[i:])
    out.extend(b[j:])
    return out
