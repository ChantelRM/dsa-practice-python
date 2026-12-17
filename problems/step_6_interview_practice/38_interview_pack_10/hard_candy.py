from typing import Any, Dict, List, Optional, Set, Tuple



def min_candies(ratings: List[int]) -> int:
    """
    Candy  [Hard]

    The problem
    -----------
    Children stand in a line. Each has a rating. You must give every child at
    least 1 candy, and a child with a HIGHER rating than a neighbour must get
    MORE candy than that neighbour.

    What is the smallest total number of candies?

    Parameters
    ----------
    ratings (List[int]): each child's rating.

    Returns
    -------
    int: the minimum total candies.

    Examples
    --------
    Example 1
        Input:  ratings = [1, 0, 2]
        Output: 5
    Example 2
        Input:  ratings = [1, 2, 2]
        Output: 4

    Aim for
    -------
    O(n) time

    Hint
    ----
    Do two passes. Left to right, make sure each child beats the left neighbour
    if rated higher. Right to left, do the same for the right neighbour (keep
    the max of both demands).
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
