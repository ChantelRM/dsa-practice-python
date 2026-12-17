"""
Solution: Split Array Largest Sum  [Hard]

Approach
--------
Binary search on the answer with a greedy feasibility check.

Complexity: O(n log(sum)) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def split_array(nums: List[int], k: int) -> int:
    def pieces_needed(limit):
        pieces, current = 1, 0
        for x in nums:
            if current + x > limit:
                pieces += 1   # start a new piece
                current = x
            else:
                current += x
        return pieces

    lo, hi = max(nums), sum(nums)  # the answer is somewhere in this range
    while lo < hi:
        mid = (lo + hi) // 2
        if pieces_needed(mid) <= k:
            hi = mid       # mid works: try something smaller
        else:
            lo = mid + 1   # mid is too small
    return lo
