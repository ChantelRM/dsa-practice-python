from typing import Any, Dict, List, Optional, Set, Tuple



def calculate(s: str) -> int:
    """
    Basic Calculator  [Hard]

    The problem
    -----------
    Evaluate a math expression written as text. It can contain whole numbers, +
    and -, round brackets, and spaces. A minus sign can appear before a bracket,
    as in "-(2+3)". There is no multiplication or division.

    Parameters
    ----------
    s (str): the expression.

    Returns
    -------
    int: the value.

    Examples
    --------
    Example 1
        Input:  s = '1 + 1'
        Output: 2
    Example 2
        Input:  s = ' 2-1 + 2 '
        Output: 3

    Aim for
    -------
    O(n) time

    Hint
    ----
    Keep a running 'result' and the current 'sign'. On '(' push the result and
    sign onto a stack and restart. On ')' finish the inner value, multiply by
    the saved sign, and add the saved result.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
