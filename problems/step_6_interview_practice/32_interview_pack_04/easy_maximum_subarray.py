from typing import Any, Dict, List, Optional, Set, Tuple



def max_subarray(nums: List[int]) -> int:
    """
    Maximum Subarray  [Easy]

    The problem
    -----------
    Find the run of neighbouring numbers (at least one number) that has the
    BIGGEST sum, and return that sum.

    Parameters
    ----------
    nums (List[int]): the numbers (at least one; can be negative).

    Returns
    -------
    int: the largest possible sum of a subarray.

    Examples
    --------
    Example 1
        Input:  nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
        Output: 6
    Example 2
        Input:  nums = [1]
        Output: 1

    Aim for
    -------
    O(n) time, O(1) space

    Hint
    ----
    Kadane's idea: at each number, decide whether the best run ending HERE is
    just this number or this number added to the best run ending at the previous
    number.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
