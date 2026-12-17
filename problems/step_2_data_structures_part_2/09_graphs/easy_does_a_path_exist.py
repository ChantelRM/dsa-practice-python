from typing import Any, Dict, List, Optional, Set, Tuple



def valid_path(n: int, edges: List[List[int]], source: int, destination: int) -> bool:
    """
    Does a Path Exist?  [Easy]

    The problem
    -----------
    There are n towns numbered 0 to n-1. Each pair [a, b] in `edges` is a two-
    way road between town a and town b.

    Can you drive from `source` to `destination`?

    Parameters
    ----------
    n (int): number of towns.
    edges (List[List[int]]): the two-way roads.
    source (int): the starting town.
    destination (int): the town you want to reach.

    Returns
    -------
    bool: True if there is a way to get there (a town can always reach itself),
    otherwise False.

    Examples
    --------
    Example 1
        Input:  n = 3, edges = [[0, 1], [1, 2], [2, 0]], source = 0, destination = 2
        Output: True
    Example 2
        Input:  n = 6, edges = [[0, 1], [0, 2], [3, 5], [5, 4], [4, 3]], source = 0, destination = 5
        Output: False

    Aim for
    -------
    O(n + number of edges) time

    Hint
    ----
    First turn the list of edges into an adjacency list (a dictionary from town
    to its neighbours). Then explore with BFS or DFS, remembering which towns
    you have visited.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
