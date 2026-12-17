from typing import Any, Dict, List, Optional, Set, Tuple



def shortest_path_binary_matrix(grid: List[List[int]]) -> int:
    """
    Shortest Path in a Binary Matrix  [Medium]

    The problem
    -----------
    A square grid has 0 for open cells and 1 for blocked cells. You start at the
    top-left cell and want to reach the bottom-right cell. You may move in all 8
    directions (including diagonals) through open cells only.

    What is the number of cells on the SHORTEST path, counting the start and the
    end cell?

    Parameters
    ----------
    grid (List[List[int]]): an n x n grid of 0s and 1s.

    Returns
    -------
    int: the length of the shortest path, or -1 if there is no path.

    Examples
    --------
    Example 1
        Input:  grid = [[0, 1], [1, 0]]
        Output: 2
    Example 2
        Input:  grid = [[0, 0, 0], [1, 1, 0], [1, 1, 0]]
        Output: 4

    Aim for
    -------
    O(n^2) time and space

    Hint
    ----
    'Shortest path when every step costs the same' is the classic job of BFS.
    Store the distance together with each cell in the queue.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
