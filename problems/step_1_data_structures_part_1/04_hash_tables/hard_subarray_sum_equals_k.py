from typing import Any, Dict, List, Optional, Set, Tuple



def subarray_sum_k(nums: List[int], k: int) -> int:
    """
    Subarray Sum Equals K  [Hard]

    The problem
    -----------
    A subarray is a run of numbers that sit next to each other in the list.
    Count how many subarrays add up to exactly k.

    The numbers can be negative, so a simple sliding window does not work.

    Parameters
    ----------
    nums (List[int]): the numbers (can be negative or zero).
    k (int): the sum we are looking for.

    Returns
    -------
    int: the number of subarrays whose sum is k.

    Examples
    --------
    Example 1
        Input:  nums = [1, 1, 1], k = 2
        Output: 2
    Example 2
        Input:  nums = [1, 2, 3], k = 3
        Output: 2

    Aim for
    -------
    O(n) time, O(n) space

    Hint
    ----
    Let 'prefix' be the sum of everything so far. A subarray ending here sums to
    k exactly when an earlier prefix equals (prefix - k). Count those with a
    dictionary.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
