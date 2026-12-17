from typing import Any, Dict, List, Optional, Set, Tuple



def is_balanced(s: str) -> bool:
    """
    Balanced Brackets  [Easy]

    The problem
    -----------
    A string contains only these brackets: ( ) [ ] { }.

    The string is 'balanced' when every opening bracket is closed by the SAME
    kind of bracket, and the brackets close in the right order. For example
    "([])" is balanced but "([)]" is not.

    Parameters
    ----------
    s (str): the string of brackets. It can be empty.

    Returns
    -------
    bool: True if the brackets are balanced, otherwise False. An empty string is
    balanced.

    Examples
    --------
    Example 1
        Input:  s = '()[]{}'
        Output: True
    Example 2
        Input:  s = '(]'
        Output: False

    Aim for
    -------
    O(n) time, O(n) space

    Hint
    ----
    Push every opening bracket on a stack. When you see a closing bracket, the
    top of the stack must be its partner.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
