from typing import Any, Dict, List, Optional, Set, Tuple



def minimum_cost_connect(n: int, connections: List[List[int]]) -> int:
    """
    Connecting Cities With Minimum Cost  [Medium]

    The problem
    -----------
    There are n cities numbered 1 to n. Each entry [a, b, cost] says you can
    build a road between city a and city b for that cost.

    What is the smallest total cost to connect ALL cities (directly or through
    other cities)?

    Parameters
    ----------
    n (int): the number of cities.
    connections (List[List[int]]): possible roads [city1, city2, cost].

    Returns
    -------
    int: the minimum total cost, or -1 if it is impossible to connect all
    cities.

    Examples
    --------
    Example 1
        Input:  n = 3, connections = [[1, 2, 5], [1, 3, 6], [2, 3, 1]]
        Output: 6
    Example 2
        Input:  n = 4, connections = [[1, 2, 3], [3, 4, 4]]
        Output: -1

    Aim for
    -------
    O(E log E) time

    Hint
    ----
    Build an adjacency list, then run Prim from city 1. If you could not visit
    every city at the end, the answer is -1.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
