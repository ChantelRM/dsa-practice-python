from typing import Any, Dict, List, Optional, Set, Tuple



def find_median_sorted_arrays(nums1: List[int], nums2: List[int]) -> float:
    """
    Median of Two Sorted Arrays  [Hard]

    The problem
    -----------
    You have two sorted lists. Find the median of ALL their numbers together (as
    if they were merged). For an even count, the median is the average of the
    two middle numbers.

    Merging is easy and O(n + m). The challenge: reach O(log(min(n, m))) by
    binary searching how to split the lists.

    Parameters
    ----------
    nums1 (List[int]): a sorted list.
    nums2 (List[int]): another sorted list. At least one of them is not empty.

    Returns
    -------
    float: the median.

    Examples
    --------
    Example 1
        Input:  nums1 = [1, 3], nums2 = [2]
        Output: 2.0
    Example 2
        Input:  nums1 = [1, 2], nums2 = [3, 4]
        Output: 2.5

    Aim for
    -------
    O(log(min(n, m))) time

    Hint
    ----
    Start with the simple merge approach so you have a working answer. For the
    fast way, cut BOTH lists so that the left pieces together hold half the
    numbers and every left number is <= every right number.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
