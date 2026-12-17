"""
Solution: Plus One  [Easy]

Approach
--------
Add with carry from the right.

Complexity: O(n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def plus_one(digits: List[int]) -> List[int]:
    digits = list(digits)
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0  # 9 + 1 = 10: write 0 and carry the 1 to the left
    return [1] + digits  # every digit was 9 (like 999 -> 1000)
