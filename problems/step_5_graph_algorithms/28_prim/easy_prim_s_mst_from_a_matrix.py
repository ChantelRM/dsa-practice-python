from typing import Any, Dict, List, Optional, Set, Tuple



def prim_matrix(matrix: List[List[int]]) -> int:
    """
    Prim's MST From a Matrix  [Easy]

    The problem
    -----------
    A graph with n nodes is given as an n x n matrix. matrix[i][j] is the weight
    of the edge between i and j, or 0 if there is NO edge. The graph is
    undirected (the matrix is symmetric) and connected.

    Use PRIM's algorithm: start from node 0 and keep adding the cheapest edge
    that reaches a NEW node.

    Parameters
    ----------
    matrix (List[List[int]]): the weights, 0 meaning 'no edge'.

    Returns
    -------
    int: the total weight of the minimum spanning tree.

    Examples
    --------
    Example 1
        Input:  matrix = [[0, 2, 0, 6, 0], [2, 0, 3, 8, 5], [0, 3, 0, 0, 7], [6, 8, 0, 0, 9], [0, 5, 7, 9, 0]]
        Output: 16
    Example 2
        Input:  matrix = [[0]]
        Output: 0

    Aim for
    -------
    O(n^2 log n) with a matrix

    Hint
    ----
    Keep a min-heap of (weight, node) for edges leaving the part of the graph
    you have already built. Pop the cheapest; if its node is new, add it and
    push its edges.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
