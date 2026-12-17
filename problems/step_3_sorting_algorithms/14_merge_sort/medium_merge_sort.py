from typing import Any, Dict, List, Optional, Set, Tuple



def merge_sort(nums: List[int]) -> List[int]:
    """
    Merge Sort  [Medium]

    The problem
    -----------
    Sort a list using MERGE SORT.

    Merge sort is 'divide and conquer': split the list in half, sort each half
    (by calling yourself again), then merge the two sorted halves together. A
    list of 0 or 1 items is already sorted. Write the algorithm yourself: do not
    use sorted() or list.sort().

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
    O(n log n) time, O(n) space

    Hint
    ----
    Base case: 0 or 1 items. Otherwise split at the middle, sort both halves
    with recursion, and merge them like in the easy problem.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
