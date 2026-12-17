from typing import Any, Dict, List, Optional, Set, Tuple



def shortest_palindrome(s: str) -> str:
    """
    Shortest Palindrome  [Hard]

    The problem
    -----------
    You may ADD letters only at the FRONT of the text. Make the text a
    palindrome (reads the same forwards and backwards) by adding as few letters
    as possible.

    Example: "aacecaaa" -> "aaacecaaa" and "abcd" -> "dcbabcd".

    Idea: find the longest PREFIX of s that is already a palindrome. The rest of
    the text, reversed, goes in front.

    Parameters
    ----------
    s (str): any text of lowercase letters.

    Returns
    -------
    str: the shortest palindrome you can make.

    Examples
    --------
    Example 1
        Input:  s = 'aacecaaa'
        Output: 'aaacecaaa'
    Example 2
        Input:  s = 'abcd'
        Output: 'dcbabcd'

    Aim for
    -------
    O(n) time with KMP (O(n^2) is a fine first answer)

    Hint
    ----
    Easy version: for each possible prefix length (longest first), check if that
    prefix is a palindrome. That is O(n^2). The fast version uses the KMP prefix
    table on s + '#' + reversed(s).
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
