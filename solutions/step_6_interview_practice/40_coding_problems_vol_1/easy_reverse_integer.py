"""
Solution: Reverse Integer  [Easy]

Approach
--------
String reversal plus an overflow check.

Complexity: O(digits) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def reverse_integer(x: int) -> int:
    sign = -1 if x < 0 else 1
    reversed_number = sign * int(str(abs(x))[::-1])
    if reversed_number < -2 ** 31 or reversed_number > 2 ** 31 - 1:
        return 0
    return reversed_number
