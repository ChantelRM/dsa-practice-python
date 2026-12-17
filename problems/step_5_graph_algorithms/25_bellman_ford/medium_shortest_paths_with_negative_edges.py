from typing import Any, Dict, List, Optional, Set, Tuple



def shortest_with_negatives(n: int, edges: List[List[int]], source: int) -> List[Optional[int]]:
    """
    Shortest Paths With Negative Edges  [Medium]

    The problem
    -----------
    A directed graph has n nodes (0 to n-1). Each edge [u, v, w] goes from u to
    v with cost w, and w can be NEGATIVE (so Dijkstra's algorithm does not
    work!). You are promised there is no negative cycle.

    Use Bellman-Ford to find the cheapest cost from `source` to every node.

    Parameters
    ----------
    n (int): the number of nodes.
    edges (List[List[int]]): directed edges [from, to, cost].
    source (int): the starting node.

    Returns
    -------
    List[Optional[int]]: the cheapest cost to each node (index = node). Use None
    for nodes that cannot be reached.

    Examples
    --------
    Example 1
        Input:  n = 5, edges = [[0, 1, 6], [0, 3, 7], [1, 2, 5], [1, 3, 8], [1, 4, -4], [2, 1, -2], [3, 2, -3], [3, 4, 9], [4, 0, 2], [4, 2, 7]], source = 0
        Output: [0, 2, 4, 7, -2]
    Example 2
        Input:  n = 3, edges = [[0, 1, 4]], source = 0
        Output: [0, 4, None]

    Aim for
    -------
    O(V * E) time

    Hint
    ----
    Set dist[source] = 0 and everything else to 'unknown' (None). Repeat n - 1
    times: for every edge, if its start is known and the new cost is better,
    update the end node.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
