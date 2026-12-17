"""
Solution: Maximum Subarray  [Easy]

Approach
--------
Kadane's algorithm.

Complexity: O(n) time, O(1) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def max_subarray(nums: List[int]) -> int:
    best = current = nums[0]
    for x in nums[1:]:
        current = max(x, current + x)  # either start fresh at x, or extend the run
        best = max(best, current)
    return best
