from typing import Any, Dict, List, Optional, Set, Tuple



def longest_palindrome_length(s: str) -> int:
    """
    Longest Palindromic Substring (Length)  [Medium]

    The problem
    -----------
    A palindrome reads the same forwards and backwards. Find the length of the
    LONGEST palindrome that is a substring (letters next to each other) of s.

    Parameters
    ----------
    s (str): any text.

    Returns
    -------
    int: the length of the longest palindromic substring. 0 for empty text.

    Examples
    --------
    Example 1
        Input:  s = 'babad'
        Output: 3
    Example 2
        Input:  s = 'cbbd'
        Output: 2

    Aim for
    -------
    O(n^2) time, O(1) space

    Hint
    ----
    Every palindrome has a centre (a letter, or the gap between two letters).
    Try each centre and expand outwards while the letters match.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
