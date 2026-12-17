from typing import Any, Dict, List, Optional, Set, Tuple



def is_palindrome(s: str) -> bool:
    """
    Valid Palindrome  [Easy]

    The problem
    -----------
    A palindrome reads the same forwards and backwards. For this problem, ignore
    everything that is not a letter or digit, and ignore upper/lower case.

    Example: "A man, a plan, a canal: Panama" is a palindrome.

    Parameters
    ----------
    s (str): any text.

    Returns
    -------
    bool: True if the cleaned-up text is a palindrome. Empty or only-symbols
    text counts as True.

    Examples
    --------
    Example 1
        Input:  s = 'A man, a plan, a canal: Panama'
        Output: True
    Example 2
        Input:  s = 'race a car'
        Output: False

    Aim for
    -------
    O(n) time, O(1) space

    Hint
    ----
    Two pointers, one at each end. Skip characters that are not letters or
    digits (str.isalnum()), then compare.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
