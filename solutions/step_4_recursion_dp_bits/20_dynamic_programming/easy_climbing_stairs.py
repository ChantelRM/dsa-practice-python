"""
Solution: Climbing Stairs  [Easy]

Approach
--------
Dynamic programming: each step's answer is the sum of the previous two. We
only keep the last two values.

Complexity: O(n) time, O(1) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def climb_stairs(n: int) -> int:
    if n <= 2:
        return n
    prev, cur = 1, 2  # ways to reach step 1 and step 2
    for _ in range(3, n + 1):
        prev, cur = cur, prev + cur  # ways(i) = ways(i-1) + ways(i-2)
    return cur
