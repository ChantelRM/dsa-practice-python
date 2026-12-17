from typing import Any, Dict, List, Optional, Set, Tuple



def days_until_warmer(temps: List[int]) -> List[int]:
    """
    Daily Temperatures  [Medium]

    The problem
    -----------
    You are given the temperature for each day. For every day, work out how many
    days you must wait until a WARMER day arrives. If no warmer day ever comes,
    the answer for that day is 0.

    Parameters
    ----------
    temps (List[int]): the temperature of each day, in order.

    Returns
    -------
    List[int]: a list the same length as temps. answer[i] is the number of days
    to wait after day i, or 0.

    Examples
    --------
    Example 1
        Input:  temps = [73, 74, 75, 71, 69, 72, 76, 73]
        Output: [1, 1, 4, 2, 1, 1, 0, 0]
    Example 2
        Input:  temps = [30, 40, 50, 60]
        Output: [1, 1, 1, 0]

    Aim for
    -------
    O(n) time, O(n) space

    Hint
    ----
    Keep a stack of day numbers that have not found a warmer day yet. A new warm
    day can answer many of them at once.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
