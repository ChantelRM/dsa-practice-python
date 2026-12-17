from typing import Any, Dict, List, Optional, Set, Tuple



def first_missing_positive(nums: List[int]) -> int:
    """
    First Missing Positive  [Hard]

    The problem
    -----------
    Find the smallest positive whole number (1, 2, 3, ...) that is NOT in the
    list.

    Hard mode: do it in O(n) time and O(1) extra space. Hint: the answer is
    always between 1 and len(nums) + 1, so you can use the list itself like a
    counting-sort table: try to put every number x in position x - 1.

    Parameters
    ----------
    nums (List[int]): any whole numbers (can be negative, zero or huge).

    Returns
    -------
    int: the smallest missing positive number.

    Examples
    --------
    Example 1
        Input:  nums = [1, 2, 0]
        Output: 3
    Example 2
        Input:  nums = [3, 4, -1, 1]
        Output: 2

    Aim for
    -------
    O(n) time, O(1) extra space

    Hint
    ----
    Number x belongs at index x - 1. Swap numbers into their home positions
    (ignore numbers outside 1..n). Then the first position that holds the wrong
    number reveals the answer.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
