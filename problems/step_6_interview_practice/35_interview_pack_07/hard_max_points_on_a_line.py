from typing import Any, Dict, List, Optional, Set, Tuple



def max_points(points: List[List[int]]) -> int:
    """
    Max Points on a Line  [Hard]

    The problem
    -----------
    Each point is [x, y] on a flat plane. Find the largest number of points that
    all lie on the SAME straight line.

    Parameters
    ----------
    points (List[List[int]]): distinct points.

    Returns
    -------
    int: the biggest number of points on one line (0 for an empty list).

    Examples
    --------
    Example 1
        Input:  points = [[1, 1], [2, 2], [3, 3]]
        Output: 3
    Example 2
        Input:  points = [[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]
        Output: 4

    Aim for
    -------
    O(n^2) time

    Hint
    ----
    Pick one point as an anchor, and count how many other points share the same
    SLOPE from it. Avoid decimals: store the slope as a reduced pair (dx, dy)
    using math.gcd.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
