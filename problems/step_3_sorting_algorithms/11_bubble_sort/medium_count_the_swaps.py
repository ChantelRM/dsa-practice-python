from typing import Any, Dict, List, Optional, Set, Tuple



def bubble_sort_swaps(nums: List[int]) -> int:
    """
    Count the Swaps  [Medium]

    The problem
    -----------
    Run bubble sort on the list (swap neighbours that are in the wrong order,
    over and over until sorted). Do not return the sorted list. Instead, return
    HOW MANY swaps were made in total.

    Parameters
    ----------
    nums (List[int]): the numbers.

    Returns
    -------
    int: the total number of swaps bubble sort makes.

    Examples
    --------
    Example 1
        Input:  nums = [3, 2, 1]
        Output: 3
    Example 2
        Input:  nums = [1, 2, 3]
        Output: 0

    Aim for
    -------
    O(n^2) time

    Hint
    ----
    Just add a counter to bubble sort. (Fun fact: the answer is the number of
    'inversions': pairs where a bigger number comes before a smaller one.)
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
