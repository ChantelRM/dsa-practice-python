from typing import Any, Dict, List, Optional, Set, Tuple



def maximum_gap(nums: List[int]) -> int:
    """
    Maximum Gap  [Medium]

    The problem
    -----------
    Look at the numbers in SORTED order. Find the biggest difference between two
    numbers that are next to each other in that sorted order.

    Return 0 if the list has fewer than 2 numbers. (Easy way: sort and check.
    Hard way: do it in O(n) with buckets or radix sort.)

    Parameters
    ----------
    nums (List[int]): non-negative whole numbers.

    Returns
    -------
    int: the maximum gap between sorted neighbours.

    Examples
    --------
    Example 1
        Input:  nums = [3, 6, 9, 1]
        Output: 3
    Example 2
        Input:  nums = [10]
        Output: 0

    Aim for
    -------
    O(n) time

    Hint
    ----
    Start with the simple way (sort, then compare neighbours). Then try radix
    sort first and scan the result.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
