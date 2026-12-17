from typing import Any, Dict, List, Optional, Set, Tuple



def min_window(s: str, t: str) -> str:
    """
    Minimum Window Substring  [Hard]

    The problem
    -----------
    Find the SHORTEST piece of text `s` (a substring) that contains every letter
    of `t`, including repeated letters. If `t` has two 'a's, the piece must have
    at least two 'a's.

    Parameters
    ----------
    s (str): the text to search in.
    t (str): the letters you need.

    Returns
    -------
    str: the shortest such substring (the leftmost one if there is a tie), or ""
    if none exists.

    Examples
    --------
    Example 1
        Input:  s = 'ADOBECODEBANC', t = 'ABC'
        Output: 'BANC'
    Example 2
        Input:  s = 'a', t = 'a'
        Output: 'a'

    Aim for
    -------
    O(len(s) + len(t)) time

    Hint
    ----
    Sliding window. Move the right edge until the window has everything. Then
    move the left edge as far as you can while it still has everything. Record
    the best size each time.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
