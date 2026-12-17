from typing import Any, Dict, List, Optional, Set, Tuple



def network_delay_time(times: List[List[int]], n: int, k: int) -> int:
    """
    Network Delay Time  [Medium]

    The problem
    -----------
    A signal is sent from node k in a network of n nodes (numbered 1 to n). Each
    entry [u, v, w] in `times` means a signal travelling from u to v takes w
    time units (one-way).

    How long until ALL nodes have received the signal?

    Parameters
    ----------
    times (List[List[int]]): the directed links [from, to, travel time].
    n (int): the number of nodes.
    k (int): the node that sends the signal.

    Returns
    -------
    int: the time when the last node receives the signal, or -1 if some node
    never receives it.

    Examples
    --------
    Example 1
        Input:  times = [[2, 1, 1], [2, 3, 1], [3, 4, 1]], n = 4, k = 2
        Output: 2
    Example 2
        Input:  times = [[1, 2, 1]], n = 2, k = 1
        Output: 1

    Aim for
    -------
    O((V + E) log V) time

    Hint
    ----
    Run Dijkstra from k. The signal reaches the LAST node at the largest of all
    shortest distances. If you did not reach all n nodes, return -1.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
