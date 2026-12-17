from typing import Any, Dict, List, Optional, Set, Tuple



def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
    """
    Merge Intervals  [Medium]

    The problem
    -----------
    Each interval is [start, end]. Merge every group of intervals that overlap
    (touching at one point counts as overlapping), so that only separate
    intervals remain.

    Parameters
    ----------
    intervals (List[List[int]]): the intervals, in any order.

    Returns
    -------
    List[List[int]]: the merged intervals, sorted by start.

    Examples
    --------
    Example 1
        Input:  intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
        Output: [[1, 6], [8, 10], [15, 18]]
    Example 2
        Input:  intervals = [[1, 4], [4, 5]]
        Output: [[1, 5]]

    Aim for
    -------
    O(n log n) time

    Hint
    ----
    Sort by start. Then compare each interval with the LAST merged one: if it
    starts before (or at) that one's end, they overlap.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
