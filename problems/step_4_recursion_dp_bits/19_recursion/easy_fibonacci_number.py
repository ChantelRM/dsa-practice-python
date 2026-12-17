from typing import Any, Dict, List, Optional, Set, Tuple



def fibonacci(n: int) -> int:
    """
    Fibonacci Number  [Easy]

    The problem
    -----------
    The Fibonacci numbers start 0, 1, and then every number is the sum of the
    two before it: 0, 1, 1, 2, 3, 5, 8, 13, ...

    Write a RECURSIVE function that returns the n-th Fibonacci number (counting
    from n = 0). A plain recursive version gets very slow for big n. Can you
    make it fast by remembering answers you already worked out (memoization)?

    Parameters
    ----------
    n (int): which Fibonacci number you want (0 <= n <= 40).

    Returns
    -------
    int: the n-th Fibonacci number.

    Examples
    --------
    Example 1
        Input:  n = 0
        Output: 0
    Example 2
        Input:  n = 1
        Output: 1

    Aim for
    -------
    O(n) time with memoization

    Hint
    ----
    Base cases: fib(0) = 0 and fib(1) = 1. Otherwise fib(n) = fib(n-1) +
    fib(n-2). Store every result in a dictionary so you never compute the same
    one twice.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
