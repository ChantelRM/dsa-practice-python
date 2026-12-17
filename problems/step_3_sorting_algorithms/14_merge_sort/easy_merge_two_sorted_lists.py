from typing import Any, Dict, List, Optional, Set, Tuple



def merge_sorted(a: List[int], b: List[int]) -> List[int]:
    """
    Merge Two Sorted Lists  [Easy]

    The problem
    -----------
    You have two lists that are each already sorted from smallest to biggest.
    Combine them into ONE sorted list. This 'merge' step is the heart of merge
    sort.

    Parameters
    ----------
    a (List[int]): a sorted list.
    b (List[int]): another sorted list.

    Returns
    -------
    List[int]: a new sorted list with all the numbers of a and b.

    Examples
    --------
    Example 1
        Input:  a = [1, 3, 5], b = [2, 4, 6]
        Output: [1, 2, 3, 4, 5, 6]
    Example 2
        Input:  a = [], b = [1]
        Output: [1]

    Aim for
    -------
    O(len(a) + len(b)) time

    Hint
    ----
    Use one pointer per list. Compare the two front numbers, take the smaller,
    and move that pointer. When one list runs out, copy the rest of the other.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
