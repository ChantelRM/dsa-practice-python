from typing import Any, Dict, List, Optional, Set, Tuple



def top_k_frequent(nums: List[int], k: int) -> List[int]:
    """
    Top K Frequent Elements  [Medium]

    The problem
    -----------
    Find the k numbers that appear MOST OFTEN in the list.

    Parameters
    ----------
    nums (List[int]): the numbers.
    k (int): how many frequent numbers to return.

    Returns
    -------
    List[int]: the k most frequent numbers, in any order. (Tests always have a
    clear answer.)

    Examples
    --------
    Example 1
        Input:  nums = [1, 1, 1, 2, 2, 3], k = 2
        Output: [1, 2]
    Example 2
        Input:  nums = [1], k = 1
        Output: [1]

    Aim for
    -------
    O(n log k) time

    Hint
    ----
    First count each number (a dictionary or Counter). Then pick the k biggest
    counts: a heap of size k does it well.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
