from typing import Any, Dict, List, Optional, Set, Tuple



def count_set_bits(n: int) -> int:
    """
    Count the 1 Bits  [Easy]

    The problem
    -----------
    Every whole number is stored as 0s and 1s (binary). For example 7 is 111 and
    8 is 1000.

    Count how many 1s are in the binary form of n.

    Parameters
    ----------
    n (int): a whole number that is 0 or more.

    Returns
    -------
    int: the number of 1 bits.

    Examples
    --------
    Example 1
        Input:  n = 0
        Output: 0
    Example 2
        Input:  n = 7
        Output: 3

    Aim for
    -------
    O(number of 1 bits) time

    Hint
    ----
    n & (n - 1) switches off the lowest 1 bit of n. Repeat until n becomes 0,
    counting how many times you did it. (Or check the last bit with n & 1 and
    shift with n >>= 1.)
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
