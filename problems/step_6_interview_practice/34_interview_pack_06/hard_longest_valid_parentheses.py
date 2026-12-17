from typing import Any, Dict, List, Optional, Set, Tuple



def longest_valid_parentheses(s: str) -> int:
    """
    Longest Valid Parentheses  [Hard]

    The problem
    -----------
    The text contains only '(' and ')'. Find the length of the longest run of
    neighbouring characters that forms a correctly matched set of brackets.

    For ")()())" the answer is 4 (the middle "()()").

    Parameters
    ----------
    s (str): a string made only of '(' and ')'.

    Returns
    -------
    int: the length of the longest valid (well-formed) substring.

    Examples
    --------
    Example 1
        Input:  s = '(()'
        Output: 2
    Example 2
        Input:  s = ')()())'
        Output: 4

    Aim for
    -------
    O(n) time

    Hint
    ----
    Use a stack of INDEXES instead of characters. Start it with -1. After you
    match a pair, the length of the valid run is (current index - index now on
    top of the stack).
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
