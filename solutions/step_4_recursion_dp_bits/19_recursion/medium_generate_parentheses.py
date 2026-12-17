"""
Solution: Generate Parentheses  [Medium]

Approach
--------
Backtracking with two counters (opened, closed). Only valid choices are
explored.

Complexity: O(4^n / sqrt(n)) results (Catalan number)
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def generate_parentheses(n: int) -> List[str]:
    result = []

    def build(current, opened, closed):
        if len(current) == 2 * n:
            result.append(current)
            return
        if opened < n:               # we may still open a bracket
            build(current + "(", opened + 1, closed)
        if closed < opened:          # we may close only if something is open
            build(current + ")", opened, closed + 1)

    build("", 0, 0)
    return result
