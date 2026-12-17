from typing import Any, Dict, List, Optional, Set, Tuple



def has_negative_cycle(n: int, edges: List[List[int]]) -> bool:
    """
    Detect a Negative Cycle  [Easy]

    The problem
    -----------
    A directed graph has n nodes (0 to n-1). Each edge [u, v, w] goes from u to
    v with 'cost' w. Costs can be NEGATIVE.

    A negative cycle is a loop of edges whose costs add up to less than 0: going
    around it forever keeps making the total smaller and smaller.

    Use the BELLMAN-FORD idea to check whether the graph has one anywhere.

    Parameters
    ----------
    n (int): the number of nodes.
    edges (List[List[int]]): directed edges [from, to, cost].

    Returns
    -------
    bool: True if there is a negative cycle, otherwise False.

    Examples
    --------
    Example 1
        Input:  n = 3, edges = [[0, 1, 1], [1, 2, -1], [2, 0, -1]]
        Output: True
    Example 2
        Input:  n = 3, edges = [[0, 1, 1], [1, 2, 2]]
        Output: False

    Aim for
    -------
    O(V * E) time

    Hint
    ----
    'Relax' every edge again and again: if dist[u] + w < dist[v], update
    dist[v]. Without negative cycles, everything settles within n - 1 rounds. If
    it still changes after that, there is a negative cycle.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
