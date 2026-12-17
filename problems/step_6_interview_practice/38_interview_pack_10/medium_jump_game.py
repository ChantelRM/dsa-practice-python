from typing import Any, Dict, List, Optional, Set, Tuple



def can_jump(nums: List[int]) -> bool:
    """
    Jump Game  [Medium]

    The problem
    -----------
    You stand on the first square of a row. nums[i] is the MAXIMUM number of
    squares you can jump forward from square i. Can you reach the LAST square?

    Parameters
    ----------
    nums (List[int]): the maximum jump length of each square (0 or more).

    Returns
    -------
    bool: True if you can reach the last square.

    Examples
    --------
    Example 1
        Input:  nums = [2, 3, 1, 1, 4]
        Output: True
    Example 2
        Input:  nums = [3, 2, 1, 0, 4]
        Output: False

    Aim for
    -------
    O(n) time, O(1) space

    Hint
    ----
    You do not need to try every jump. Just track the furthest square you can
    possibly reach. If you reach a square beyond that, you are stuck.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
