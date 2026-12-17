from typing import Any, Dict, List, Optional, Set, Tuple



def rotate_list(nums: List[int], k: int) -> List[int]:
    """
    Rotate List to the Right  [Medium]

    The problem
    -----------
    Rotate the list to the RIGHT by k places: the last k items move to the
    front. For [1, 2, 3, 4, 5, 6, 7] and k = 3 the result is [5, 6, 7, 1, 2, 3,
    4].

    k can be bigger than the length of the list.

    Parameters
    ----------
    nums (List[int]): the numbers.
    k (int): how many places to rotate (0 or more).

    Returns
    -------
    List[int]: a new, rotated list.

    Examples
    --------
    Example 1
        Input:  nums = [1, 2, 3, 4, 5, 6, 7], k = 3
        Output: [5, 6, 7, 1, 2, 3, 4]
    Example 2
        Input:  nums = [-1, -100, 3, 99], k = 2
        Output: [3, 99, -1, -100]

    Aim for
    -------
    O(n) time

    Hint
    ----
    First reduce k with k % len(nums). Then the answer is the last k items
    followed by everything else (list slicing!). Watch out for k = 0.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
