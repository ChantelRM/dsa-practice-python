from typing import Any, Dict, List, Optional, Set, Tuple



def minutes_to_rot(grid: List[List[int]]) -> int:
    """
    Rotting Oranges  [Medium]

    The problem
    -----------
    A grid shows a box of oranges. Each cell is:
    0 = empty, 1 = fresh orange, 2 = rotten orange.

    Every minute, each fresh orange that is directly next to a rotten one (up,
    down, left or right) becomes rotten.

    How many minutes pass until there are no fresh oranges left? If some fresh
    orange can never rot, return -1.

    Parameters
    ----------
    grid (List[List[int]]): the grid of 0s, 1s and 2s.

    Returns
    -------
    int: the number of minutes needed, 0 if there were no fresh oranges to begin
    with, or -1 if impossible.

    Examples
    --------
    Example 1
        Input:  grid = [[2, 1, 1], [1, 1, 0], [0, 1, 1]]
        Output: 4
    Example 2
        Input:  grid = [[2, 1, 1], [0, 1, 1], [1, 0, 1]]
        Output: -1

    Aim for
    -------
    O(rows * cols) time and space

    Hint
    ----
    Start with ALL the rotten oranges in a queue at the same time. Process the
    queue one minute (one 'layer') at a time.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
