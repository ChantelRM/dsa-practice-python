"""
Solution: Merge Intervals  [Medium]

Approach
--------
Sort by start; extend the last interval or open a new one.

Complexity: O(n log n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)  # overlaps the last one: stretch it
        else:
            merged.append([start, end])
    return merged
