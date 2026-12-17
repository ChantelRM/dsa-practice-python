from typing import Any, Dict, List, Optional, Set, Tuple



def num_islands(grid: List[List[int]]) -> int:
    """
    Number of Islands  [Medium]

    The problem
    -----------
    A grid shows a map. 1 is land and 0 is water. An island is a group of land
    cells connected up, down, left or right.

    Count the islands.

    Parameters
    ----------
    grid (List[List[int]]): the map of 0s and 1s. It can be empty.

    Returns
    -------
    int: the number of islands.

    Examples
    --------
    Example 1
        Input:  grid = [[1, 1, 0, 0, 0], [1, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 1]]
        Output: 3
    Example 2
        Input:  grid = []
        Output: 0

    Aim for
    -------
    O(rows * cols) time

    Hint
    ----
    When you find a land cell, count one island, then 'sink' the whole island
    (turn all its land to water) so you never count it again.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
