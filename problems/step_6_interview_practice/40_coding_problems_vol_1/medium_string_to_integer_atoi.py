from typing import Any, Dict, List, Optional, Set, Tuple



def string_to_integer(s: str) -> int:
    """
    String to Integer (atoi)  [Medium]

    The problem
    -----------
    Convert text to a number, like the C function atoi. Follow these steps in
    order:
    1. Skip any spaces at the start.
    2. Read an optional '+' or '-' sign.
    3. Read digits until you meet something that is not a digit.
    4. If there were no digits, the answer is 0.
    5. Clamp the result into the 32-bit range [-2^31, 2^31 - 1].

    Parameters
    ----------
    s (str): any text.

    Returns
    -------
    int: the number that was read.

    Examples
    --------
    Example 1
        Input:  s = '42'
        Output: 42
    Example 2
        Input:  s = '   -42'
        Output: -42

    Aim for
    -------
    O(n) time

    Hint
    ----
    Walk through the characters with an index i. Do the four steps in order. At
    the end, use min() and max() to clamp the answer.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
