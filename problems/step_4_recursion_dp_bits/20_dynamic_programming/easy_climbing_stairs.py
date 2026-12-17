from typing import Any, Dict, List, Optional, Set, Tuple



def climb_stairs(n: int) -> int:
    """
    Climbing Stairs  [Easy]

    The problem
    -----------
    You are climbing a staircase with n steps. Each time you can climb either 1
    step or 2 steps.

    In how many different ways can you reach the top?

    Parameters
    ----------
    n (int): the number of steps (1 <= n <= 40).

    Returns
    -------
    int: the number of different ways.

    Examples
    --------
    Example 1
        Input:  n = 1
        Output: 1
    Example 2
        Input:  n = 2
        Output: 2

    Aim for
    -------
    O(n) time, O(1) space

    Hint
    ----
    To land on step i, your last move came from step i-1 or step i-2. So ways(i)
    = ways(i-1) + ways(i-2). Look familiar?
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
