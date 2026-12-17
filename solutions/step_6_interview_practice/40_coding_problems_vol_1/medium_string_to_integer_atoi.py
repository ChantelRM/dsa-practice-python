"""
Solution: String to Integer (atoi)  [Medium]

Approach
--------
A small hand-written parser followed by clamping.

Complexity: O(n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def string_to_integer(s: str) -> int:
    i, n = 0, len(s)
    while i < n and s[i] == " ":
        i += 1
    sign = 1
    if i < n and s[i] in "+-":
        sign = -1 if s[i] == "-" else 1
        i += 1
    value = 0
    while i < n and s[i].isdigit():
        value = value * 10 + int(s[i])
        i += 1
    value *= sign
    return max(-2 ** 31, min(2 ** 31 - 1, value))
