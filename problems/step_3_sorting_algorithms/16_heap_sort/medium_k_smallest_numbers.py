from typing import Any, Dict, List, Optional, Set, Tuple



def k_smallest(nums: List[int], k: int) -> List[int]:
    """
    K Smallest Numbers  [Medium]

    The problem
    -----------
    Return the k smallest numbers in the list, sorted from smallest to biggest.
    If k is 0, return an empty list.

    Try to do better than sorting everything: a heap can find them faster when k
    is small.

    Parameters
    ----------
    nums (List[int]): the numbers.
    k (int): how many small numbers you want (0 <= k <= len(nums)).

    Returns
    -------
    List[int]: the k smallest numbers in ascending order.

    Examples
    --------
    Example 1
        Input:  nums = [7, 10, 4, 3, 20, 15], k = 3
        Output: [3, 4, 7]
    Example 2
        Input:  nums = [1], k = 1
        Output: [1]

    Aim for
    -------
    O(n + k log n) time

    Hint
    ----
    Build a min-heap, then pop k times. (A max-heap of size k works too and uses
    less memory.)
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
