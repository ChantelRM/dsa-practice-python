from typing import Any, Dict, List, Optional, Set, Tuple



def generate_parentheses(n: int) -> List[str]:
    """
    Generate Parentheses  [Medium]

    The problem
    -----------
    Given n pairs of round brackets, write down every possible string of those
    brackets where all brackets are correctly matched ("well-formed").

    For n = 2 the answers are "(())" and "()()".

    Parameters
    ----------
    n (int): the number of pairs (0 <= n <= 8).

    Returns
    -------
    List[str]: all well-formed strings, in any order. For n = 0 return [""].

    Examples
    --------
    Example 1
        Input:  n = 1
        Output: ['()']
    Example 2
        Input:  n = 2
        Output: ['(())', '()()']

    Aim for
    -------
    O(4^n / sqrt(n)) results (Catalan number)

    Hint
    ----
    Build the string one character at a time. You can add '(' while you have
    used fewer than n. You can add ')' only if there are more '(' than ')' so
    far.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
