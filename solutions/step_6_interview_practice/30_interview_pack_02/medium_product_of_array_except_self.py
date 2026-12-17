"""
Solution: Product of Array Except Self  [Medium]

Approach
--------
Prefix and suffix products, built in two passes using the answer list
itself.

Complexity: O(n) time, O(1) extra space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def product_except_self(nums: List[int]) -> List[int]:
    n = len(nums)
    answer = [1] * n
    prefix = 1
    for i in range(n):          # answer[i] = product of everything to the LEFT of i
        answer[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(n - 1, -1, -1):  # multiply by everything to the RIGHT of i
        answer[i] *= suffix
        suffix *= nums[i]
    return answer
