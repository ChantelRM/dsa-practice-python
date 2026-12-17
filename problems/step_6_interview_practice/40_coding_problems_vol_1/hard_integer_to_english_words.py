from typing import Any, Dict, List, Optional, Set, Tuple



def number_to_words(num: int) -> str:
    """
    Integer to English Words  [Hard]

    The problem
    -----------
    Write a whole number in English words, with each word starting with a
    capital letter and words separated by single spaces. Do not use the word
    'and'.

    Examples: 123 -> "One Hundred Twenty Three", 1000010 -> "One Million Ten".

    Parameters
    ----------
    num (int): a whole number from 0 up to 2,147,483,647.

    Returns
    -------
    str: the number in English words. 0 is "Zero".

    Examples
    --------
    Example 1
        Input:  num = 123
        Output: 'One Hundred Twenty Three'
    Example 2
        Input:  num = 12345
        Output: 'Twelve Thousand Three Hundred Forty Five'

    Aim for
    -------
    O(digits) time

    Hint
    ----
    Split the number into groups of three digits (billions, millions, thousands,
    the rest). Write a helper that turns 0-999 into words, then add the scale
    word after each non-zero group.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
