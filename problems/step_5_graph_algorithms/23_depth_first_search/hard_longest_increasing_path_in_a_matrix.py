from typing import Any, Dict, List, Optional, Set, Tuple



def longest_increasing_path(matrix: List[List[int]]) -> int:
    """
    Longest Increasing Path in a Matrix  [Hard]

    The problem
    -----------
    You have a grid of numbers. From any cell you may move up, down, left or
    right, but only to a cell with a STRICTLY BIGGER number.

    What is the length (number of cells) of the longest path you can make?

    Parameters
    ----------
    matrix (List[List[int]]): the grid of numbers. It may be empty.

    Returns
    -------
    int: the length of the longest increasing path. 0 for an empty grid.

    Examples
    --------
    Example 1
        Input:  matrix = [[9, 9, 4], [6, 6, 8], [2, 1, 1]]
        Output: 4
    Example 2
        Input:  matrix = [[3, 4, 5], [3, 2, 6], [2, 2, 1]]
        Output: 4

    Aim for
    -------
    O(rows * cols) time and space

    Hint
    ----
    Since you only go UP in value, you can never go in circles, so no 'seen' set
    is needed. But the same cell is reached again and again: remember (memoize)
    its answer.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
