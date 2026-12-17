from typing import Any, Dict, List, Optional, Set, Tuple



def flatten(nested: List[Any]) -> List[Any]:
    """
    Flatten a Nested List  [Easy]

    The problem
    -----------
    A list can contain other lists, which can contain other lists, and so on.
    Turn it into one flat list that holds all the non-list items in the original
    left-to-right order.

    Parameters
    ----------
    nested (List[Any]): a list whose items are numbers, strings or more lists.

    Returns
    -------
    List[Any]: a flat list with no lists inside.

    Examples
    --------
    Example 1
        Input:  nested = [1, [2, [3, [4]]], 5]
        Output: [1, 2, 3, 4, 5]
    Example 2
        Input:  nested = []
        Output: []

    Aim for
    -------
    O(total items) time

    Hint
    ----
    Use isinstance(item, list) to check. For a list item, call your own function
    on it (recursion) and add the result.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
