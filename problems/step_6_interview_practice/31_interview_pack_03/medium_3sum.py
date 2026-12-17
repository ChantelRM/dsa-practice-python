from typing import Any, Dict, List, Optional, Set, Tuple



def three_sum(nums: List[int]) -> List[List[int]]:
    """
    3Sum  [Medium]

    The problem
    -----------
    Find ALL groups of three DIFFERENT positions whose numbers add up to 0. The
    answer must not contain the same group of numbers twice.

    Parameters
    ----------
    nums (List[int]): the numbers.

    Returns
    -------
    List[List[int]]: every unique triplet [a, b, c] with a + b + c = 0. Order
    does not matter.

    Examples
    --------
    Example 1
        Input:  nums = [-1, 0, 1, 2, -1, -4]
        Output: [[-1, -1, 2], [-1, 0, 1]]
    Example 2
        Input:  nums = [0, 1, 1]
        Output: []

    Aim for
    -------
    O(n^2) time

    Hint
    ----
    Sort first. Fix one number, then use two pointers (one from each end of the
    rest) to find a pair that makes the total 0. Skip repeated numbers so you do
    not report the same triplet twice.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
