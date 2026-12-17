from typing import Any, Dict, List, Optional, Set, Tuple



def stable_selection_sort(records: List[Tuple[int, str]]) -> List[Tuple[int, str]]:
    """
    Stable Selection Sort  [Hard]

    The problem
    -----------
    Normal selection sort is NOT stable: when two items have the same key,
    swapping can change their original order.

    Each record is a pair (key, label). Sort the records by key from small to
    big, but records with the SAME key must keep the order they had in the
    input. Use a selection-sort style: select the minimum, but instead of
    swapping, shift the items in between.

    Parameters
    ----------
    records (List[Tuple[int, str]]): pairs of (key, label). Sort by key only.

    Returns
    -------
    List[Tuple[int, str]]: a new, stably sorted list.

    Examples
    --------
    Example 1
        Input:  records = [(2, 'a'), (1, 'b'), (2, 'c'), (1, 'd')]
        Output: [(1, 'b'), (1, 'd'), (2, 'a'), (2, 'c')]
    Example 2
        Input:  records = []
        Output: []

    Aim for
    -------
    O(n^2) time

    Hint
    ----
    A swap can jump an item over its equal-key twin. Avoid swaps: remove the
    smallest item and INSERT it at position i so everything else just shifts one
    place right.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
