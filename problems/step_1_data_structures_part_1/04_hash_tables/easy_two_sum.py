from typing import Any, Dict, List, Optional, Set, Tuple



def two_sum(nums: List[int], target: int) -> List[int]:
    """
    Two Sum  [Easy]

    The problem
    -----------
    Find two DIFFERENT positions in the list whose numbers add up to the target.
    You can assume there is at most one answer.

    Parameters
    ----------
    nums (List[int]): the numbers.
    target (int): the sum we want.

    Returns
    -------
    List[int]: the two indexes [i, j] with i < j. If no pair exists, return an
    empty list [].

    Examples
    --------
    Example 1
        Input:  nums = [2, 7, 11, 15], target = 9
        Output: [0, 1]
    Example 2
        Input:  nums = [3, 2, 4], target = 6
        Output: [1, 2]

    Aim for
    -------
    O(n) time, O(n) space

    Hint
    ----
    For each number x, the partner you need is target - x. A dictionary tells
    you instantly whether you have seen it.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
