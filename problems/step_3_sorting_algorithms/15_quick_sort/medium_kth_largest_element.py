from typing import Any, Dict, List, Optional, Set, Tuple



def find_kth_largest(nums: List[int], k: int) -> int:
    """
    Kth Largest Element  [Medium]

    The problem
    -----------
    Find the k-th LARGEST number in the list (k = 1 means the biggest).
    Duplicates count separately: in [5, 5, 4], the 2nd largest is 5.

    You could sort the whole list, but quick sort's partition idea
    ('quickselect') lets you only work on the part that matters.

    Parameters
    ----------
    nums (List[int]): the numbers.
    k (int): which largest number you want (1 <= k <= len(nums)).

    Returns
    -------
    int: the k-th largest number.

    Examples
    --------
    Example 1
        Input:  nums = [3, 2, 1, 5, 6, 4], k = 2
        Output: 5
    Example 2
        Input:  nums = [3, 2, 3, 1, 2, 4, 5, 5, 6], k = 4
        Output: 4

    Aim for
    -------
    O(n) on average

    Hint
    ----
    Partition around a pivot. Look at how many numbers ended up on each side:
    that tells you which side contains the answer, so you can ignore the other
    side.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
