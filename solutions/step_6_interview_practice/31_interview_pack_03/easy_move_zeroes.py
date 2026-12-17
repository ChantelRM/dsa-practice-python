"""
Solution: Move Zeroes  [Easy]

Approach
--------
Collect the non-zeros, then pad with zeros.

Complexity: O(n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def move_zeroes(nums: List[int]) -> List[int]:
    out = [x for x in nums if x != 0]
    return out + [0] * (len(nums) - len(out))
