"""
Solution: Daily Temperatures  [Medium]

Approach
--------
Monotonic stack: the stack holds days that are still waiting for a warmer
day. Each new day pops every colder day from the stack and fills in their
answers.

Complexity: O(n) time, O(n) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def days_until_warmer(temps: List[int]) -> List[int]:
    answer = [0] * len(temps)
    stack = []  # indexes of days still waiting for a warmer day
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            answer[j] = i - j
        stack.append(i)
    return answer
