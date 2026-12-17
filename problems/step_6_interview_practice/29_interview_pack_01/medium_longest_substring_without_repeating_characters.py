from typing import Any, Dict, List, Optional, Set, Tuple



def length_of_longest_substring(s: str) -> int:
    """
    Longest Substring Without Repeating Characters  [Medium]

    The problem
    -----------
    A substring is a piece of the text made of letters that sit next to each
    other. Find the length of the LONGEST substring in which no letter appears
    twice.

    Parameters
    ----------
    s (str): any text.

    Returns
    -------
    int: the length of the longest substring with all different characters.

    Examples
    --------
    Example 1
        Input:  s = 'abcabcbb'
        Output: 3
    Example 2
        Input:  s = 'bbbbb'
        Output: 1

    Aim for
    -------
    O(n) time

    Hint
    ----
    Sliding window: grow the window to the right. When a letter repeats inside
    it, move the left edge to just after the earlier copy.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
