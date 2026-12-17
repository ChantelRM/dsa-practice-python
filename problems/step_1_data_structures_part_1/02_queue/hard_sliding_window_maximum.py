from typing import Any, Dict, List, Optional, Set, Tuple



def max_sliding_window(nums: List[int], k: int) -> List[int]:
    """
    Sliding Window Maximum  [Hard]

    The problem
    -----------
    Imagine a window of size k sliding from the left end of the list to the
    right end, one step at a time.

    For every position of the window, write down the biggest number inside it.

    Parameters
    ----------
    nums (List[int]): the numbers.
    k (int): the size of the window (1 <= k <= len(nums)).

    Returns
    -------
    List[int]: the maximum of each window, from left to right. It has len(nums)
    - k + 1 items.

    Examples
    --------
    Example 1
        Input:  nums = [1, 3, -1, -3, 5, 3, 6, 7], k = 3
        Output: [3, 3, 5, 5, 6, 7]
    Example 2
        Input:  nums = [1], k = 1
        Output: [1]

    Aim for
    -------
    O(n) time, O(k) space

    Hint
    ----
    Checking every window with max() is too slow. Keep a deque of indexes whose
    numbers go from biggest to smallest. The front is always the window's
    maximum.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
