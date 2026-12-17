from typing import Any, Dict, List, Optional, Set, Tuple



def search_rotated(nums: List[int], target: int) -> int:
    """
    Search in a Rotated Sorted Array  [Medium]

    The problem
    -----------
    A sorted list (no repeats) was 'rotated': some items from the front were
    moved to the back, like [4, 5, 6, 7, 0, 1, 2]. Find the index of `target` in
    O(log n) time.

    Parameters
    ----------
    nums (List[int]): the rotated list.
    target (int): the number to find.

    Returns
    -------
    int: the index of target, or -1.

    Examples
    --------
    Example 1
        Input:  nums = [4, 5, 6, 7, 0, 1, 2], target = 0
        Output: 4
    Example 2
        Input:  nums = [4, 5, 6, 7, 0, 1, 2], target = 3
        Output: -1

    Aim for
    -------
    O(log n) time

    Hint
    ----
    At least ONE half of the list (left of mid or right of mid) is always
    properly sorted. Find which one, check if the target is inside that half,
    and choose a side.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
