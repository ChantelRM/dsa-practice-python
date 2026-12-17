from typing import Any, Dict, List, Optional, Set, Tuple



def count_smaller(nums: List[int]) -> List[int]:
    """
    Count of Smaller Numbers After Self  [Hard]

    The problem
    -----------
    For every number in the list, count how many numbers to its RIGHT are
    strictly smaller than it.

    Idea: go from right to left and keep a sorted list of what you have seen.
    Inserting each number into that sorted list (like insertion sort!) tells you
    its position, and that position IS the answer.

    Parameters
    ----------
    nums (List[int]): the numbers.

    Returns
    -------
    List[int]: counts[i] is the number of smaller elements to the right of
    nums[i].

    Examples
    --------
    Example 1
        Input:  nums = [5, 2, 6, 1]
        Output: [2, 1, 1, 0]
    Example 2
        Input:  nums = [-1]
        Output: [0]

    Aim for
    -------
    O(n^2) worst case with list.insert (O(n log n) is possible with a merge sort or a Fenwick tree)

    Hint
    ----
    Process from the right. The `bisect` module can find where a number would be
    inserted into a sorted list, and list.insert puts it there.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
