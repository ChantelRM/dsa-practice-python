from typing import Any, Dict, List, Optional, Set, Tuple



def insertion_sort(nums: List[int]) -> List[int]:
    """
    Insertion Sort  [Easy]

    The problem
    -----------
    Sort a list from smallest to biggest using INSERTION SORT.

    Insertion sort works like sorting playing cards in your hand: take the next
    card and slide it left until it sits in the right place among the cards you
    already sorted. Write the algorithm yourself: do not use sorted() or
    list.sort().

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
    O(n^2) worst case, O(n) when nearly sorted

    Hint
    ----
    Hold the current number in a variable, shift every bigger number on its left
    one step to the right, then drop the number in the gap.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
