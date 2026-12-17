from typing import Any, Dict, List, Optional, Set, Tuple



def radix_sort_with_negatives(nums: List[int]) -> List[int]:
    """
    Radix Sort With Negatives  [Hard]

    The problem
    -----------
    Plain radix sort breaks on negative numbers (a minus sign is not a digit!).
    Make a radix sort that works for ANY whole numbers.

    Plan: split into negatives and non-negatives. Radix sort the absolute values
    of the negatives, reverse that result (because -90 is smaller than -45), put
    the minus signs back, and then add the sorted non-negatives.

    Parameters
    ----------
    nums (List[int]): whole numbers, positive, negative or zero.

    Returns
    -------
    List[int]: a new list in ascending order.

    Examples
    --------
    Example 1
        Input:  nums = [170, -45, 75, -90, 802, 24, 2, 66]
        Output: [-90, -45, 2, 24, 66, 75, 170, 802]
    Example 2
        Input:  nums = []
        Output: []

    Aim for
    -------
    O(d * (n + 10)) time

    Hint
    ----
    Write a helper that radix sorts non-negative numbers (your easy solution).
    Call it twice: once for the negatives' absolute values and once for the
    rest.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
