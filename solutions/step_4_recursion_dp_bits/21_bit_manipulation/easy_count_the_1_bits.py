"""
Solution: Count the 1 Bits  [Easy]

Approach
--------
Brian Kernighan's trick: each n &= n - 1 removes exactly one 1 bit.

Complexity: O(number of 1 bits) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def count_set_bits(n: int) -> int:
    count = 0
    while n:
        n &= n - 1  # this removes the lowest 1 bit
        count += 1
    return count
