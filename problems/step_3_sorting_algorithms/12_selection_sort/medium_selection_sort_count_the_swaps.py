from typing import Any, Dict, List, Optional, Set, Tuple



def selection_sort_swaps(nums: List[int]) -> int:
    """
    Selection Sort: Count the Swaps  [Medium]

    The problem
    -----------
    Run selection sort (each round, swap the smallest number of the unsorted
    part to the front of that part). Count how many swaps actually move
    something.

    If the smallest number is already in the right place, nothing is swapped and
    nothing is counted.

    Parameters
    ----------
    nums (List[int]): the numbers.

    Returns
    -------
    int: the number of real swaps (swapping a position with itself does not
    count).

    Examples
    --------
    Example 1
        Input:  nums = [3, 1, 2]
        Output: 2
    Example 2
        Input:  nums = [1, 2, 3]
        Output: 0

    Aim for
    -------
    O(n^2) time

    Hint
    ----
    Same as selection sort, but only count when the smallest index is different
    from i. Use a strict < so the first smallest number wins ties.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
