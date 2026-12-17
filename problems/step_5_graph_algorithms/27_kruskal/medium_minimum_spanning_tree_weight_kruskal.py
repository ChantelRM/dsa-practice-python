from typing import Any, Dict, List, Optional, Set, Tuple



def kruskal_mst_weight(n: int, edges: List[List[int]]) -> int:
    """
    Minimum Spanning Tree Weight (Kruskal)  [Medium]

    The problem
    -----------
    A graph has n nodes (0 to n-1) and undirected weighted edges [a, b, weight].
    A minimum spanning tree (MST) connects ALL nodes using the cheapest set of
    edges (with no cycles).

    Use KRUSKAL's algorithm: sort the edges by weight, then take each edge if it
    connects two groups that are not yet connected.

    Parameters
    ----------
    n (int): the number of nodes.
    edges (List[List[int]]): undirected edges [a, b, weight].

    Returns
    -------
    int: the total weight of the MST, or -1 if the graph is not connected (no
    spanning tree exists).

    Examples
    --------
    Example 1
        Input:  n = 4, edges = [[0, 1, 1], [1, 2, 2], [0, 2, 3], [2, 3, 4]]
        Output: 7
    Example 2
        Input:  n = 3, edges = [[0, 1, 5]]
        Output: -1

    Aim for
    -------
    O(E log E) time

    Hint
    ----
    Sort edges cheapest-first. Walk through them: use an edge only if its two
    ends are in different groups (Union-Find tells you), then join the groups. A
    spanning tree of n nodes has exactly n - 1 edges.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
