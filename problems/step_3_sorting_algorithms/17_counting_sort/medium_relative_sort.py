from typing import Any, Dict, List, Optional, Set, Tuple



def relative_sort(arr1: List[int], arr2: List[int]) -> List[int]:
    """
    Relative Sort  [Medium]

    The problem
    -----------
    Sort `arr1` so that numbers appear in the SAME ORDER as they do in `arr2`.
    Every number of arr2 is also in arr1.

    Numbers of arr1 that are NOT in arr2 go at the end, sorted from smallest to
    biggest. Repeated numbers stay together (all copies are placed at once).

    Parameters
    ----------
    arr1 (List[int]): the numbers to arrange.
    arr2 (List[int]): the wanted order (no repeats).

    Returns
    -------
    List[int]: the rearranged numbers.

    Examples
    --------
    Example 1
        Input:  arr1 = [2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19], arr2 = [2, 1, 4, 3, 9, 6]
        Output: [2, 2, 2, 1, 4, 3, 3, 9, 6, 7, 19]
    Example 2
        Input:  arr1 = [28, 6, 22, 8, 44, 17], arr2 = [22, 28, 8, 6]
        Output: [22, 28, 8, 6, 17, 44]

    Aim for
    -------
    O(n + m) time plus sorting the leftovers

    Hint
    ----
    Count every number in arr1. Then for each number of arr2, write it out as
    many times as counted. Finally write the leftovers in ascending order.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
