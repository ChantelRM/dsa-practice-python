"""
Solution: Two Sum  [Easy]

Approach
--------
One pass with a dictionary of numbers we have already seen. Look up the
partner before adding the current number.

Complexity: O(n) time, O(n) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def two_sum(nums: List[int], target: int) -> List[int]:
    seen = {}  # number -> index where we saw it
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []
