from typing import Any, Dict, List, Optional, Set, Tuple



def two_sum_sorted(numbers: List[int], target: int) -> List[int]:
    """
    Two Sum II (Sorted Input)  [Easy]

    The problem
    -----------
    The list is sorted from small to big. Find two numbers that add up to the
    target and return their POSITIONS, counting from 1 (not 0). Exactly one
    answer exists.

    Because the list is sorted, you do not need a dictionary: two pointers are
    enough.

    Parameters
    ----------
    numbers (List[int]): a sorted list.
    target (int): the sum you want.

    Returns
    -------
    List[int]: [index1, index2] (1-based) with index1 < index2.

    Examples
    --------
    Example 1
        Input:  numbers = [2, 7, 11, 15], target = 9
        Output: [1, 2]
    Example 2
        Input:  numbers = [2, 3, 4], target = 6
        Output: [1, 3]

    Aim for
    -------
    O(n) time, O(1) space

    Hint
    ----
    Put one pointer at each end. If the sum is too small, move the left pointer
    right. If it is too big, move the right pointer left.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
