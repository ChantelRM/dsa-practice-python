"""
Solution: Basic Calculator  [Hard]

Approach
--------
Single pass with a stack for brackets.

Complexity: O(n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def calculate(s: str) -> int:
    result = 0
    sign = 1
    number = 0
    stack = []  # remembers (result so far, sign before the bracket) when we enter a bracket
    for ch in s:
        if ch.isdigit():
            number = number * 10 + int(ch)
        elif ch in "+-":
            result += sign * number
            number = 0
            sign = 1 if ch == "+" else -1
        elif ch == "(":
            stack.append(result)
            stack.append(sign)
            result, sign = 0, 1
        elif ch == ")":
            result += sign * number
            number = 0
            result *= stack.pop()   # the sign in front of the bracket
            result += stack.pop()   # what we had before the bracket
    return result + sign * number
