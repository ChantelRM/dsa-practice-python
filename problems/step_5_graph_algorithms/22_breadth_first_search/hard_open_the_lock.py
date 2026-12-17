from typing import Any, Dict, List, Optional, Set, Tuple



def open_lock(deadends: List[str], target: str) -> int:
    """
    Open the Lock  [Hard]

    The problem
    -----------
    A lock has 4 wheels, each showing a digit 0-9. Turning a wheel up or down by
    one step moves it to the next digit, and 9 wraps around to 0 (and 0 to 9).
    The lock starts at "0000".

    Some combinations are 'dead ends': if the lock shows one of them, it jams
    and you cannot turn it any more.

    What is the smallest number of turns needed to show `target`?

    Parameters
    ----------
    deadends (List[str]): the jammed combinations, each a 4-digit string.
    target (str): the combination that opens the lock.

    Returns
    -------
    int: the minimum number of turns, or -1 if it is impossible.

    Examples
    --------
    Example 1
        Input:  deadends = ['0201', '0101', '0102', '1212', '2002'], target = '0202'
        Output: 6
    Example 2
        Input:  deadends = ['8888'], target = '0009'
        Output: 1

    Aim for
    -------
    O(10^4 * 8) time at most

    Hint
    ----
    Every combination is a node in a graph. Each node has 8 neighbours (4 wheels
    x up/down). Run BFS from '0000' and skip dead ends.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
