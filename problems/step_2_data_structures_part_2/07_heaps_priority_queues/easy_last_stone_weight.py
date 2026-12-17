from typing import Any, Dict, List, Optional, Set, Tuple



def last_stone_weight(stones: List[int]) -> int:
    """
    Last Stone Weight  [Easy]

    The problem
    -----------
    You have a pile of stones, each with a weight. Each turn, take the two
    HEAVIEST stones and smash them together:
    - if they weigh the same, both are destroyed.
    - if not, the lighter one is destroyed and the heavier one shrinks by the
    lighter one's weight.

    Keep going until at most one stone is left.

    Parameters
    ----------
    stones (List[int]): the weights (all positive).

    Returns
    -------
    int: the weight of the last stone, or 0 if no stones are left.

    Examples
    --------
    Example 1
        Input:  stones = [2, 7, 4, 1, 8, 1]
        Output: 1
    Example 2
        Input:  stones = [1]
        Output: 1

    Aim for
    -------
    O(n log n) time

    Hint
    ----
    You always need the maximum. Python's heapq gives the MINIMUM, so store each
    weight as a negative number.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
