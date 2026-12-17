from typing import Any, Dict, List, Optional, Set, Tuple



def edit_distance(a: str, b: str) -> int:
    """
    Edit Distance  [Hard]

    The problem
    -----------
    You may change word `a` into word `b` using three moves, each costing 1:
    - insert a letter
    - delete a letter
    - replace a letter with another letter

    What is the FEWEST number of moves needed?

    Parameters
    ----------
    a (str): the starting word.
    b (str): the word you want.

    Returns
    -------
    int: the minimum number of moves.

    Examples
    --------
    Example 1
        Input:  a = 'horse', b = 'ros'
        Output: 3
    Example 2
        Input:  a = 'intention', b = 'execution'
        Output: 5

    Aim for
    -------
    O(len(a) * len(b)) time and space

    Hint
    ----
    Build a table where cell (i, j) answers the same question for the first i
    letters of a and the first j letters of b. If the last letters match, copy
    the diagonal. Otherwise take 1 + the smallest of three neighbours.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
