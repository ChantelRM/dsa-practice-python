"""
Solution: Rotate List to the Right  [Medium]

Approach
--------
Modulo plus two slices.

Complexity: O(n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def rotate_list(nums: List[int], k: int) -> List[int]:
    if not nums:
        return []
    k %= len(nums)  # rotating by the length brings you back to the start
    if k == 0:
        return list(nums)
    return nums[-k:] + nums[:-k]
