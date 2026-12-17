from typing import Any, Dict, List, Optional, Set, Tuple



def minimum_effort_path(heights: List[List[int]]) -> int:
    """
    Path With Minimum Effort  [Hard]

    The problem
    -----------
    You are hiking on a grid where each cell has a height. You start at the top-
    left and want to reach the bottom-right, moving up, down, left or right.

    The 'effort' of a route is the BIGGEST height difference between two cells
    that are next to each other on that route. (It is not the total, just the
    biggest single step.)

    Find the route with the smallest effort.

    Parameters
    ----------
    heights (List[List[int]]): the grid of heights (at least 1 x 1).

    Returns
    -------
    int: the minimum effort.

    Examples
    --------
    Example 1
        Input:  heights = [[1, 2, 2], [3, 8, 2], [5, 3, 5]]
        Output: 2
    Example 2
        Input:  heights = [[1, 2, 3], [3, 8, 4], [5, 3, 5]]
        Output: 1

    Aim for
    -------
    O(rows * cols * log(rows * cols)) time

    Hint
    ----
    This is Dijkstra, but a route's 'cost' is the MAX step instead of the SUM.
    When you extend a route, new cost = max(old cost, this step's height
    difference).
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
