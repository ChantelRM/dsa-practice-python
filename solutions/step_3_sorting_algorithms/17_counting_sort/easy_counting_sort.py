"""
Solution: Counting Sort  [Easy]

Approach
--------
Tally each value, then output values in order using the tallies.

Complexity: O(n + max) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def counting_sort(nums: List[int]) -> List[int]:
    if not nums:
        return []
    counts = [0] * (max(nums) + 1)
    for x in nums:
        counts[x] += 1
    out = []
    for value, how_many in enumerate(counts):
        out.extend([value] * how_many)
    return out
