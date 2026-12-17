"""
Solution: Single Number II  [Medium]

Approach
--------
Two bit-masks act as a base-3 counter for every bit position at once. Bits
that appear 3 times reset to 0; only the single number's bits stay in
'ones'.

Complexity: O(n) time, O(1) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def single_number_ii(nums: List[int]) -> int:
    ones = 0   # bits that have appeared 1 time (mod 3)
    twos = 0   # bits that have appeared 2 times (mod 3)
    for x in nums:
        ones = (ones ^ x) & ~twos
        twos = (twos ^ x) & ~ones
    return ones
