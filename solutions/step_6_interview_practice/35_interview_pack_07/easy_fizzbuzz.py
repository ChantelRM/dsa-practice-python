"""
Solution: FizzBuzz  [Easy]

Approach
--------
One loop with if/elif checks, FizzBuzz first.

Complexity: O(n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def fizz_buzz(n: int) -> List[str]:
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            out.append("FizzBuzz")
        elif i % 3 == 0:
            out.append("Fizz")
        elif i % 5 == 0:
            out.append("Buzz")
        else:
            out.append(str(i))
    return out
