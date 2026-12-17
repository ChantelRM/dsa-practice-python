from typing import Any, Dict, List, Optional, Set, Tuple



def count_n_queens(n: int) -> int:
    """
    N-Queens: Count the Solutions  [Hard]

    The problem
    -----------
    Place n chess queens on an n x n board so that no two queens attack each
    other. Queens attack along their row, their column and both diagonals.

    Count how many different ways there are to place all n queens.

    Parameters
    ----------
    n (int): the board size (1 <= n <= 9).

    Returns
    -------
    int: the number of valid arrangements.

    Examples
    --------
    Example 1
        Input:  n = 1
        Output: 1
    Example 2
        Input:  n = 2
        Output: 0

    Aim for
    -------
    Exponential, but pruning makes n = 8 instant

    Hint
    ----
    Place one queen per row, row by row. For each row try every column. Remember
    which columns and diagonals are taken (row - col and row + col identify the
    diagonals). If you hit a dead end, undo the last choice.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
