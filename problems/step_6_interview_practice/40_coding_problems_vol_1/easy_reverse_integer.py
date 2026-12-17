from typing import Any, Dict, List, Optional, Set, Tuple



def reverse_integer(x: int) -> int:
    """
    Reverse Integer  [Easy]

    The problem
    -----------
    Reverse the digits of a whole number, keeping its sign. 123 becomes 321,
    -123 becomes -321, and 120 becomes 21.

    If the reversed number does not fit in a signed 32-bit integer (below -2^31
    or above 2^31 - 1), return 0.

    Parameters
    ----------
    x (int): any whole number.

    Returns
    -------
    int: the reversed number, or 0 if it overflows 32 bits.

    Examples
    --------
    Example 1
        Input:  x = 123
        Output: 321
    Example 2
        Input:  x = -123
        Output: -321

    Aim for
    -------
    O(digits) time

    Hint
    ----
    Turn the absolute value into text, reverse the text, turn it back into a
    number, put the sign back, then check the 32-bit limits.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
