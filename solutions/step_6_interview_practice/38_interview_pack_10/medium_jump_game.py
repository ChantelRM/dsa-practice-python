"""
Solution: Jump Game  [Medium]

Approach
--------
Greedy: maintain the furthest reachable index.

Complexity: O(n) time, O(1) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def can_jump(nums: List[int]) -> bool:
    farthest = 0  # the furthest square we can reach so far
    for i, jump in enumerate(nums):
        if i > farthest:
            return False  # we can never get to square i
        farthest = max(farthest, i + jump)
    return True
