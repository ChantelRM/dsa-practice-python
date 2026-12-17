"""
Solution: Largest Number  [Hard]

Approach
--------
Sort the numbers as strings with a custom comparison: a goes before b when
a+b > b+a. Join them; handle the all-zero case.

Complexity: O(n log n) comparisons
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def largest_number(nums: List[int]) -> str:
    from functools import cmp_to_key

    words = [str(n) for n in nums]

    def compare(a, b):
        if a + b > b + a:
            return -1  # a should come first
        if a + b < b + a:
            return 1
        return 0

    words.sort(key=cmp_to_key(compare))
    result = "".join(words)
    return "0" if result and result[0] == "0" else result
