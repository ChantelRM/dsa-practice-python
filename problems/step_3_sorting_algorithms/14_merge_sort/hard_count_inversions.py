from typing import Any, Dict, List, Optional, Set, Tuple



def count_inversions(nums: List[int]) -> int:
    """
    Count Inversions  [Hard]

    The problem
    -----------
    An 'inversion' is a pair of positions (i, j) with i < j where nums[i] >
    nums[j]. In other words, a bigger number sits BEFORE a smaller one.

    Count all inversions. A sorted list has 0. A list in reverse order has the
    maximum.

    Checking all pairs is O(n^2). Can you count them while doing a merge sort?

    Parameters
    ----------
    nums (List[int]): the numbers.

    Returns
    -------
    int: the number of inversions.

    Examples
    --------
    Example 1
        Input:  nums = [2, 4, 1, 3, 5]
        Output: 3
    Example 2
        Input:  nums = [5, 4, 3, 2, 1]
        Output: 10

    Aim for
    -------
    O(n log n) time

    Hint
    ----
    While merging, when you take a number from the RIGHT half before the left
    half is empty, that number is smaller than every number still waiting in the
    left half. Each of those is an inversion.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
