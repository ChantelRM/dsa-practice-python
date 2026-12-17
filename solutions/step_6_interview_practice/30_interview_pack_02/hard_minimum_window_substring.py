"""
Solution: Minimum Window Substring  [Hard]

Approach
--------
Sliding window with a counter of letters still needed.

Complexity: O(len(s) + len(t)) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def min_window(s: str, t: str) -> str:
    from collections import Counter

    if not t or len(t) > len(s):
        return ""
    need = Counter(t)
    missing = len(t)  # how many needed letters are still missing from the window
    best_start, best_len = 0, float("inf")
    left = 0
    for right, ch in enumerate(s):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1
        while missing == 0:  # the window is valid: try to shrink it from the left
            if right - left + 1 < best_len:
                best_start, best_len = left, right - left + 1
            need[s[left]] += 1
            if need[s[left]] > 0:
                missing += 1
            left += 1
    return "" if best_len == float("inf") else s[best_start:best_start + best_len]
