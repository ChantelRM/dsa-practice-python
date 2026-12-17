from typing import Any, Dict, List, Optional, Set, Tuple



def plus_one(digits: List[int]) -> List[int]:
    """
    Plus One  [Easy]

    The problem
    -----------
    A big number is stored as a list of its digits, most significant digit
    first: 123 is [1, 2, 3]. Add one to the number and return its digits.

    Parameters
    ----------
    digits (List[int]): the digits (no leading zeros except for the number 0
        itself).

    Returns
    -------
    List[int]: the digits of the number plus one.

    Examples
    --------
    Example 1
        Input:  digits = [1, 2, 3]
        Output: [1, 2, 4]
    Example 2
        Input:  digits = [9, 9]
        Output: [1, 0, 0]

    Aim for
    -------
    O(n) time

    Hint
    ----
    Start at the LAST digit. If it is less than 9, add 1 and stop. If it is 9,
    it becomes 0 and you carry on to the digit on its left.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
