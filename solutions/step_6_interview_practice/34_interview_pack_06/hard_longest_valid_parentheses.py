"""
Solution: Longest Valid Parentheses  [Hard]

Approach
--------
Stack of indexes with a sentinel; unmatched ')' resets the base.

Complexity: O(n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def longest_valid_parentheses(s: str) -> int:
    stack = [-1]  # indexes; the bottom holds the position just before the current valid run
    best = 0
    for i, ch in enumerate(s):
        if ch == "(":
            stack.append(i)
        else:
            stack.pop()
            if not stack:
                stack.append(i)  # this ')' can't be matched: it becomes the new base
            else:
                best = max(best, i - stack[-1])
    return best
