"""
Solution: 3Sum  [Medium]

Approach
--------
Sort + one fixed number + two pointers, skipping duplicates.

Complexity: O(n^2) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def three_sum(nums: List[int]) -> List[List[int]]:
    nums = sorted(nums)
    result = []
    for i in range(len(nums) - 2):
        if i > 0 and nums[i] == nums[i - 1]:
            continue  # skip duplicate first numbers
        left, right = i + 1, len(nums) - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1  # skip duplicates
    return result
