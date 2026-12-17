from typing import Any, Dict, List, Optional, Set, Tuple



def product_except_self(nums: List[int]) -> List[int]:
    """
    Product of Array Except Self  [Medium]

    The problem
    -----------
    For each position, find the product of ALL the other numbers. You may NOT
    use division.

    Parameters
    ----------
    nums (List[int]): the numbers (can include 0 and negatives).

    Returns
    -------
    List[int]: answer[i] is the product of every number except nums[i].

    Examples
    --------
    Example 1
        Input:  nums = [1, 2, 3, 4]
        Output: [24, 12, 8, 6]
    Example 2
        Input:  nums = [-1, 1, 0, -3, 3]
        Output: [0, 0, 9, 0, 0]

    Aim for
    -------
    O(n) time, O(1) extra space

    Hint
    ----
    Product except self = (product of everything on the left) x (product of
    everything on the right). Do a left-to-right pass, then a right-to-left
    pass.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
