from typing import Any, Dict, List, Optional, Set, Tuple



def min_meeting_rooms(intervals: List[List[int]]) -> int:
    """
    Meeting Rooms II  [Hard]

    The problem
    -----------
    Each meeting is [start, end]. Two meetings that overlap in time need
    different rooms. A meeting that ends at time 10 does NOT overlap one that
    starts at time 10.

    What is the smallest number of rooms needed for all the meetings?

    Parameters
    ----------
    intervals (List[List[int]]): the meetings.

    Returns
    -------
    int: the number of rooms needed.

    Examples
    --------
    Example 1
        Input:  intervals = [[0, 30], [5, 10], [15, 20]]
        Output: 2
    Example 2
        Input:  intervals = [[7, 10], [2, 4]]
        Output: 1

    Aim for
    -------
    O(n log n) time

    Hint
    ----
    Process meetings by start time. Keep the end times of meetings that are
    running in a min-heap. If the earliest end is before the new start, that
    room is free.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
