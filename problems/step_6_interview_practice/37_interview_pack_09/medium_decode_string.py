from typing import Any, Dict, List, Optional, Set, Tuple



def decode_string(s: str) -> str:
    """
    Decode String  [Medium]

    The problem
    -----------
    A string is 'compressed' with the rule k[text], meaning the text inside the
    brackets is repeated k times. Brackets can be nested.

    Example: "3[a2[c]]" -> "accaccacc". Decode it.

    Parameters
    ----------
    s (str): a valid encoded string made of letters, digits and [ ].

    Returns
    -------
    str: the decoded string.

    Examples
    --------
    Example 1
        Input:  s = '3[a]2[bc]'
        Output: 'aaabcbc'
    Example 2
        Input:  s = '3[a2[c]]'
        Output: 'accaccacc'

    Aim for
    -------
    O(length of the output) time

    Hint
    ----
    Use a stack. When you meet '[', save what you have built so far and the
    repeat number, then start fresh. When you meet ']', repeat the fresh text
    and glue it after the saved text.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
