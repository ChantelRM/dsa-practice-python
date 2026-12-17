from typing import Any, Dict, List, Optional, Set, Tuple



def largest_rectangle(heights: List[int]) -> int:
    """
    Largest Rectangle in Histogram  [Hard]

    The problem
    -----------
    A histogram is a row of bars that each have width 1. You are given the
    height of every bar.

    Find the area of the biggest rectangle you can draw INSIDE the histogram.
    The rectangle must be made of bars that touch each other (no gaps).

    Parameters
    ----------
    heights (List[int]): the height of each bar (all 0 or more).

    Returns
    -------
    int: the area of the largest rectangle. Return 0 for an empty list.

    Examples
    --------
    Example 1
        Input:  heights = [2, 1, 5, 6, 2, 3]
        Output: 10
    Example 2
        Input:  heights = [2, 4]
        Output: 4

    Aim for
    -------
    O(n) time, O(n) space

    Hint
    ----
    For each bar, ask: how far left and right can I stretch while staying at
    least this tall? A stack that keeps heights increasing answers this quickly.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
