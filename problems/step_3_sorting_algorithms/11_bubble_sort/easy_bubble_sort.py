from typing import Any, Dict, List, Optional, Set, Tuple



def bubble_sort(nums: List[int]) -> List[int]:
    """
    Bubble Sort  [Easy]

    The problem
    -----------
    Sort a list from the smallest number to the biggest using BUBBLE SORT.

    Bubble sort walks along the list again and again. Each time, it compares two
    neighbours and swaps them if they are in the wrong order. Big numbers
    'bubble up' to the end. Write the algorithm yourself: do not use sorted() or
    list.sort().

    Parameters
    ----------
    nums (List[int]): the numbers to sort (can be empty, can repeat, can be
        negative).

    Returns
    -------
    List[int]: a new list with the same numbers in ascending order.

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
    O(n^2) time worst case, O(n) if already sorted, O(1) extra space

    Hint
    ----
    After the first full pass, the biggest number is at the end, so each pass
    can stop one place earlier. If a pass makes no swaps, you are done.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
