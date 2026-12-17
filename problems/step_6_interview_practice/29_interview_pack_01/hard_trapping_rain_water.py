from typing import Any, Dict, List, Optional, Set, Tuple



def trap(height: List[int]) -> int:
    """
    Trapping Rain Water  [Hard]

    The problem
    -----------
    A row of bars has the given heights (each bar is 1 wide). After it rains,
    water collects in the gaps between taller bars.

    How many units of water are trapped in total?

    Parameters
    ----------
    height (List[int]): the height of each bar (0 or more).

    Returns
    -------
    int: the total units of trapped water.

    Examples
    --------
    Example 1
        Input:  height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
        Output: 6
    Example 2
        Input:  height = [4, 2, 0, 3, 2, 5]
        Output: 9

    Aim for
    -------
    O(n) time, O(1) space

    Hint
    ----
    Water above a bar = min(tallest bar to its left, tallest bar to its right) -
    the bar's own height. Two pointers can track both maximums without extra
    lists.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
