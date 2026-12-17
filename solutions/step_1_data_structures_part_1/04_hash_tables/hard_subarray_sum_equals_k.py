"""
Solution: Subarray Sum Equals K  [Hard]

Approach
--------
Prefix sums plus a dictionary that counts how often each prefix sum
occurred.

Complexity: O(n) time, O(n) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def subarray_sum_k(nums: List[int], k: int) -> int:
    count = 0
    running = 0
    seen = {0: 1}  # prefix sum -> how many times we have seen it
    for x in nums:
        running += x
        count += seen.get(running - k, 0)
        seen[running] = seen.get(running, 0) + 1
    return count
