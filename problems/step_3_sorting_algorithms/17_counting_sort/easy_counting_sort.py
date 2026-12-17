from typing import Any, Dict, List, Optional, Set, Tuple



def counting_sort(nums: List[int]) -> List[int]:
    """
    Counting Sort  [Easy]

    The problem
    -----------
    Sort a list of NON-NEGATIVE whole numbers using COUNTING SORT.

    Instead of comparing numbers, count how many times each value appears (in a
    list where the index is the value). Then write each value out as many times
    as you counted it. Write the algorithm yourself: do not use sorted() or
    list.sort().

    Parameters
    ----------
    nums (List[int]): whole numbers that are 0 or more.

    Returns
    -------
    List[int]: a new list in ascending order.

    Examples
    --------
    Example 1
        Input:  nums = [4, 2, 2, 8, 3, 3, 1]
        Output: [1, 2, 2, 3, 3, 4, 8]
    Example 2
        Input:  nums = []
        Output: []

    Aim for
    -------
    O(n + max) time

    Hint
    ----
    Make a list `counts` of size max(nums) + 1. For each number x do counts[x]
    += 1. Then walk through counts from 0 upward.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
