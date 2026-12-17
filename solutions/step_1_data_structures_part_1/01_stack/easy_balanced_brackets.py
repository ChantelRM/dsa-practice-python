"""
Solution: Balanced Brackets  [Easy]

Approach
--------
Use a stack. Opening brackets go on. A closing bracket must match the one on
top, which we pop. At the end the stack must be empty.

Complexity: O(n) time, O(n) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def is_balanced(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack
