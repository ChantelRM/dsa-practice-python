"""
Solution: Trapping Rain Water  [Hard]

Approach
--------
Two pointers from both ends. The smaller side is limited by its own max, so
we can safely count that side.

Complexity: O(n) time, O(1) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def trap(height: List[int]) -> int:
    left, right = 0, len(height) - 1
    left_max = right_max = 0
    water = 0
    while left < right:
        if height[left] < height[right]:
            left_max = max(left_max, height[left])
            water += left_max - height[left]  # water above this bar = tallest-so-far minus bar
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water
