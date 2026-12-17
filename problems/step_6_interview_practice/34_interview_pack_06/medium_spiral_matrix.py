from typing import Any, Dict, List, Optional, Set, Tuple



def spiral_order(matrix: List[List[int]]) -> List[int]:
    """
    Spiral Matrix  [Medium]

    The problem
    -----------
    Read the numbers of a grid in a SPIRAL: go right along the top row, down the
    right side, left along the bottom, up the left side, then keep spiralling
    inwards.

    Parameters
    ----------
    matrix (List[List[int]]): a grid (rows x columns). It may be empty.

    Returns
    -------
    List[int]: all the numbers in spiral order.

    Examples
    --------
    Example 1
        Input:  matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        Output: [1, 2, 3, 6, 9, 8, 7, 4, 5]
    Example 2
        Input:  matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
        Output: [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]

    Aim for
    -------
    O(rows * cols) time

    Hint
    ----
    Keep four borders: top, bottom, left, right. Walk along one side, then move
    that border inwards. Check the borders still make sense before the 3rd and
    4th sides!
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
