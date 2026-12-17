"""
Solution: Decode String  [Medium]

Approach
--------
Stack of (previous text, repeat count).

Complexity: O(length of the output) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def decode_string(s: str) -> str:
    stack = []   # saved (text before the bracket, repeat count)
    current = ""
    number = 0
    for ch in s:
        if ch.isdigit():
            number = number * 10 + int(ch)  # numbers can have several digits
        elif ch == "[":
            stack.append((current, number))
            current, number = "", 0
        elif ch == "]":
            before, times = stack.pop()
            current = before + current * times
        else:
            current += ch
    return current
