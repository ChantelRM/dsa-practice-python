"""
Solution: Largest Rectangle in Histogram  [Hard]

Approach
--------
Keep a stack of bars with increasing heights. When a shorter bar arrives,
bars taller than it can't stretch any further right, so pop them and compute
their area. The popped bar's start moves left to where it could stretch.

Complexity: O(n) time, O(n) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def largest_rectangle(heights: List[int]) -> int:
    stack = []  # pairs of (start_index, height), heights going up
    best = 0
    for i, h in enumerate(heights + [0]):  # the extra 0 flushes the stack at the end
        start = i
        while stack and stack[-1][1] > h:
            idx, height = stack.pop()
            best = max(best, height * (i - idx))
            start = idx
        stack.append((start, h))
    return best
