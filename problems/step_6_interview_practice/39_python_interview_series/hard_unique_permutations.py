from typing import Any, Dict, List, Optional, Set, Tuple



def unique_permutations(nums: List[int]) -> List[List[int]]:
    """
    Unique Permutations  [Hard]

    The problem
    -----------
    List every way to ARRANGE the numbers in a row. The input can contain
    repeated numbers, so make sure the answer does NOT contain the same
    arrangement twice.

    For [1, 1, 2] the answer is [[1,1,2], [1,2,1], [2,1,1]] (3 arrangements, not
    6).

    Parameters
    ----------
    nums (List[int]): the numbers (at most 8 of them).

    Returns
    -------
    List[List[int]]: all different arrangements, in any order. For an empty list
    return [[]].

    Examples
    --------
    Example 1
        Input:  nums = [1, 1, 2]
        Output: [[1, 1, 2], [1, 2, 1], [2, 1, 1]]
    Example 2
        Input:  nums = [1, 2, 3]
        Output: [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]

    Aim for
    -------
    O(n * n!) worst case

    Hint
    ----
    Normal backtracking builds one number at a time, trying every unused number.
    To avoid duplicates, sort first and refuse to use a number if the SAME
    number just before it has not been used yet.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
