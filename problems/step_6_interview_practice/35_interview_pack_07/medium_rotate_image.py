from typing import Any, Dict, List, Optional, Set, Tuple



def rotate_matrix(matrix: List[List[int]]) -> List[List[int]]:
    """
    Rotate Image  [Medium]

    The problem
    -----------
    A square grid of numbers represents an image. Rotate it 90 degrees
    CLOCKWISE. The top row becomes the right column.

    Parameters
    ----------
    matrix (List[List[int]]): an n x n grid.

    Returns
    -------
    List[List[int]]: a new grid, rotated clockwise.

    Examples
    --------
    Example 1
        Input:  matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        Output: [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    Example 2
        Input:  matrix = [[1]]
        Output: [[1]]

    Aim for
    -------
    O(n^2) time

    Hint
    ----
    A clockwise rotation = reverse the order of the rows, then transpose (swap
    row/column positions). Try it on paper with a 3x3 grid.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
