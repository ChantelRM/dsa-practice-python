from typing import Any, Dict, List, Optional, Set, Tuple



def binary_search(nums: List[int], target: int) -> int:
    """
    Binary Search  [Easy]

    The problem
    -----------
    The list is sorted from small to big. Find `target` by repeatedly looking at
    the MIDDLE item and throwing away the half that cannot contain it.

    Parameters
    ----------
    nums (List[int]): a sorted list (no repeats).
    target (int): the number to find.

    Returns
    -------
    int: the index of target, or -1 if it is not in the list.

    Examples
    --------
    Example 1
        Input:  nums = [-1, 0, 3, 5, 9, 12], target = 9
        Output: 4
    Example 2
        Input:  nums = [-1, 0, 3, 5, 9, 12], target = 2
        Output: -1

    Aim for
    -------
    O(log n) time

    Hint
    ----
    Keep two indexes, lo and hi. Look at mid. If it is too small, move lo past
    mid; if too big, move hi before mid. Stop when lo passes hi.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
