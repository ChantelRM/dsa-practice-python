from typing import Any, Dict, List, Optional, Set, Tuple



def quick_sort(nums: List[int]) -> List[int]:
    """
    Quick Sort  [Easy]

    The problem
    -----------
    Sort a list using QUICK SORT.

    Pick one number as the 'pivot'. Put every smaller number on its left and
    every bigger number on its right (equal numbers go in the middle). Then sort
    the left part and the right part by calling yourself again. Write the
    algorithm yourself: do not use sorted() or list.sort().

    Parameters
    ----------
    nums (List[int]): the numbers to sort.

    Returns
    -------
    List[int]: a new list in ascending order.

    Examples
    --------
    Example 1
        Input:  nums = [5, 2, 9, 1, 5, 6]
        Output: [1, 2, 5, 5, 6, 9]
    Example 2
        Input:  nums = []
        Output: []

    Aim for
    -------
    O(n log n) on average, O(n^2) in the worst case

    Hint
    ----
    Splitting into three groups (smaller, equal, bigger) is the easiest way to
    avoid trouble with repeated numbers.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
