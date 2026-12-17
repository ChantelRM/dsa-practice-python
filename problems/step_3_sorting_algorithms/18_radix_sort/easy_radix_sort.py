from typing import Any, Dict, List, Optional, Set, Tuple



def radix_sort(nums: List[int]) -> List[int]:
    """
    Radix Sort  [Easy]

    The problem
    -----------
    Sort NON-NEGATIVE whole numbers using RADIX SORT.

    Radix sort never compares two numbers. It sorts by the LAST digit first
    (using 10 buckets, one for each digit 0-9), then by the tens digit, then
    hundreds, and so on. Because each round keeps the earlier order of ties, the
    list ends up fully sorted.

    Parameters
    ----------
    nums (List[int]): whole numbers that are 0 or more.

    Returns
    -------
    List[int]: a new list in ascending order.

    Examples
    --------
    Example 1
        Input:  nums = [170, 45, 75, 90, 802, 24, 2, 66]
        Output: [2, 24, 45, 66, 75, 90, 170, 802]
    Example 2
        Input:  nums = []
        Output: []

    Aim for
    -------
    O(d * (n + 10)) time where d is the number of digits of the biggest number

    Hint
    ----
    For each digit place (1, 10, 100, ...), drop every number into bucket (x //
    place) % 10, then read the buckets 0 to 9 in order. Keep going until place
    is bigger than your biggest number.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
