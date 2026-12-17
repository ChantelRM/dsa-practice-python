from typing import Any, Dict, List, Optional, Set, Tuple



def selection_sort(nums: List[int]) -> List[int]:
    """
    Selection Sort  [Easy]

    The problem
    -----------
    Sort a list from smallest to biggest using SELECTION SORT.

    Selection sort splits the list into a sorted part (on the left) and an
    unsorted part. Each round it SELECTS the smallest number in the unsorted
    part and swaps it to the front of that part. Write the algorithm yourself:
    do not use sorted() or list.sort().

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
    O(n^2) time (always), O(1) extra space

    Hint
    ----
    For each position i, find the index of the smallest number from i to the
    end, then swap it into position i.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
