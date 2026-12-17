from typing import Any, Dict, List, Optional, Set, Tuple



def roman_to_int(s: str) -> int:
    """
    Roman to Integer  [Easy]

    The problem
    -----------
    Roman numerals use these letters: I=1, V=5, X=10, L=50, C=100, D=500,
    M=1000.

    Usually you add them up from left to right (VIII = 8). But if a smaller
    letter comes BEFORE a bigger one, you subtract it (IV = 4, IX = 9, XC = 90).

    Parameters
    ----------
    s (str): a valid Roman numeral.

    Returns
    -------
    int: its value.

    Examples
    --------
    Example 1
        Input:  s = 'III'
        Output: 3
    Example 2
        Input:  s = 'LVIII'
        Output: 58

    Aim for
    -------
    O(n) time

    Hint
    ----
    Look at each letter and the one after it. If the next letter is bigger,
    subtract this letter; otherwise add it.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
