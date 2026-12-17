from typing import Any, Dict, List, Optional, Set, Tuple



def min_cost_connect_points(points: List[List[int]]) -> int:
    """
    Min Cost to Connect All Points  [Hard]

    The problem
    -----------
    You are given points on a flat map, as [x, y]. You can lay a cable between
    any two points. The cost of a cable is the 'Manhattan distance': |x1 - x2| +
    |y1 - y2|.

    What is the smallest total cost so that ALL points are connected (directly
    or through other points)?

    Parameters
    ----------
    points (List[List[int]]): the [x, y] coordinates (all different).

    Returns
    -------
    int: the minimum total cable cost.

    Examples
    --------
    Example 1
        Input:  points = [[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]
        Output: 20
    Example 2
        Input:  points = [[3, 12], [-2, 5], [-4, 1]]
        Output: 18

    Aim for
    -------
    O(n^2 log n) time

    Hint
    ----
    Every pair of points is a possible edge, so build all of them, then it is
    just a minimum spanning tree problem. Kruskal or Prim both work.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
