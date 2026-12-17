"""
Solution: Fibonacci Number  [Easy]

Approach
--------
Recursion with a memo dictionary turns an exponential algorithm into a
linear one.

Complexity: O(n) time with memoization
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def fibonacci(n: int) -> int:
    memo = {0: 0, 1: 1}

    def fib(k):
        if k not in memo:
            memo[k] = fib(k - 1) + fib(k - 2)
        return memo[k]

    return fib(n)
