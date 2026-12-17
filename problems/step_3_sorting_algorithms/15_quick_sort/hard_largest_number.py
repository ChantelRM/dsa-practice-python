from typing import Any, Dict, List, Optional, Set, Tuple



def largest_number(nums: List[int]) -> str:
    """
    Largest Number  [Hard]

    The problem
    -----------
    Arrange the numbers in a row so that when you glue them together you get the
    BIGGEST possible number. Return it as a string, because it can be very long.

    For example [3, 30, 34, 5, 9] becomes "9534330". The trick: to compare two
    numbers a and b, check whether a+b (glued text) is bigger than b+a. This is
    a sort with your own rule.

    Parameters
    ----------
    nums (List[int]): non-negative whole numbers.

    Returns
    -------
    str: the biggest number you can make. If all numbers are 0, return "0".
    Empty list -> "".

    Examples
    --------
    Example 1
        Input:  nums = [10, 2]
        Output: '210'
    Example 2
        Input:  nums = [3, 30, 34, 5, 9]
        Output: '9534330'

    Aim for
    -------
    O(n log n) comparisons

    Hint
    ----
    Plain sorting of the numbers as text does not work ('9' vs '34'). Try each
    pair both ways: is 'a' then 'b' bigger than 'b' then 'a'? Use that as the
    sort rule (functools.cmp_to_key helps).
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
