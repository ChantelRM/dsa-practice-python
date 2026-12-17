from typing import Any, Dict, List, Optional, Set, Tuple



def single_number_ii(nums: List[int]) -> int:
    """
    Single Number II  [Medium]

    The problem
    -----------
    Every number in the list appears exactly THREE times, except for one number
    which appears only once. Find that one number.

    Do it using O(1) extra space (no dictionary!). Hint: count, for every bit
    position, how many numbers have a 1 there. That count is a multiple of 3
    plus (0 or 1).

    Parameters
    ----------
    nums (List[int]): non-negative whole numbers.

    Returns
    -------
    int: the number that appears once.

    Examples
    --------
    Example 1
        Input:  nums = [2, 2, 3, 2]
        Output: 3
    Example 2
        Input:  nums = [0, 1, 0, 1, 0, 1, 99]
        Output: 99

    Aim for
    -------
    O(n) time, O(1) space

    Hint
    ----
    Easy way: for each of the 32 bit positions, add up the bits of all numbers
    and take the total % 3. Clever way: use two variables 'ones' and 'twos' as a
    tiny counter that goes 0, 1, 2, then back to 0 for every bit.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
