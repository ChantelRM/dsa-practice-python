"""
Solution: Longest Substring Without Repeating Characters  [Medium]

Approach
--------
Sliding window plus a dictionary of last positions.

Complexity: O(n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def length_of_longest_substring(s: str) -> int:
    last_seen = {}  # character -> index where we last saw it
    start = 0       # left edge of the current window
    best = 0
    for i, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= start:
            start = last_seen[ch] + 1  # jump past the earlier copy
        last_seen[ch] = i
        best = max(best, i - start + 1)
    return best
