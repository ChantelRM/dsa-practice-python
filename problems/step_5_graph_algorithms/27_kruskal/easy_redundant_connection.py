from typing import Any, Dict, List, Optional, Set, Tuple



def find_redundant_connection(edges: List[List[int]]) -> List[int]:
    """
    Redundant Connection  [Easy]

    The problem
    -----------
    A tree with n nodes (numbered 1 to n) had ONE extra edge added, so it now
    has a cycle. The edges are given in the order they were added.

    Find the edge that can be removed so the graph becomes a tree again. If
    there are several answers, return the one that appears LAST in the input.

    Parameters
    ----------
    edges (List[List[int]]): undirected edges [a, b]. There are exactly n edges
        for n nodes.

    Returns
    -------
    List[int]: the extra edge.

    Examples
    --------
    Example 1
        Input:  edges = [[1, 2], [1, 3], [2, 3]]
        Output: [2, 3]
    Example 2
        Input:  edges = [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]
        Output: [1, 4]

    Aim for
    -------
    O(E * alpha(n)), practically O(E)

    Hint
    ----
    Use a Union-Find (disjoint set). Add the edges one by one. The first edge
    whose two ends are ALREADY in the same group is the one that makes a cycle.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
