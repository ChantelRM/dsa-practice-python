"""
Solution: Maximum XOR of Two Numbers  [Hard]

Approach
--------
Build the answer from the most significant bit down. A set of prefixes lets
us check 'does a pair XOR to candidate?' in O(1) per number.

Complexity: O(32 * n) time, O(n) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def find_max_xor(nums: List[int]) -> int:
    best = 0
    mask = 0
    for bit in range(31, -1, -1):
        mask |= 1 << bit
        prefixes = {x & mask for x in nums}  # only the bits from `bit` upward
        candidate = best | (1 << bit)         # can we get a 1 in this position too?
        # if a ^ b = candidate then a ^ candidate = b, so look it up in the set
        if any((p ^ candidate) in prefixes for p in prefixes):
            best = candidate
    return best
