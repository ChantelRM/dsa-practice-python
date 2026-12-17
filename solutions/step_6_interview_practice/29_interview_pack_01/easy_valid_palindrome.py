"""
Solution: Valid Palindrome  [Easy]

Approach
--------
Two pointers moving toward the middle, skipping non-alphanumeric characters.

Complexity: O(n) time, O(1) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def is_palindrome(s: str) -> bool:
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True
