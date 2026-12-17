"""
Solution: Longest Palindromic Substring (Length)  [Medium]

Approach
--------
Expand around each of the 2n - 1 possible centres.

Complexity: O(n^2) time, O(1) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def longest_palindrome_length(s: str) -> int:
    if not s:
        return 0

    def expand(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return right - left - 1  # length of the palindrome we found

    best = 0
    for i in range(len(s)):
        best = max(best, expand(i, i), expand(i, i + 1))  # odd-length and even-length centres
    return best
