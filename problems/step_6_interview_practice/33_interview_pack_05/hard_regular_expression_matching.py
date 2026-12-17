from typing import Any, Dict, List, Optional, Set, Tuple



def is_match(s: str, p: str) -> bool:
    """
    Regular Expression Matching  [Hard]

    The problem
    -----------
    Check if the whole text `s` matches the pattern `p`. The pattern may contain
    two special symbols:
    . (dot) matches any single character.
    * (star) means 'zero or more of the character just before it'.

    The match must cover the ENTIRE text, not just part of it.

    Parameters
    ----------
    s (str): the text (lowercase letters).
    p (str): the pattern (lowercase letters, '.' and '*'; a '*' always follows a
        letter or '.').

    Returns
    -------
    bool: True if the entire text matches the pattern.

    Examples
    --------
    Example 1
        Input:  s = 'aa', p = 'a'
        Output: False
    Example 2
        Input:  s = 'aa', p = 'a*'
        Output: True

    Aim for
    -------
    O(len(s) * len(p)) time

    Hint
    ----
    Dynamic programming table: cell (i, j) says 'do the first i letters of s
    match the first j symbols of p?'. For '*', either use zero copies (look back
    2 in p) or one more copy (look back 1 in s).
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
