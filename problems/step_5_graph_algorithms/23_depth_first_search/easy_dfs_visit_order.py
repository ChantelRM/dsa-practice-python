from typing import Any, Dict, List, Optional, Set, Tuple



def dfs_order(graph: Dict[Any, List[Any]], start: Any) -> List[Any]:
    """
    DFS Visit Order  [Easy]

    The problem
    -----------
    A graph is given as a dictionary: each key is a node and its value is the
    list of neighbours you can walk to.

    Walk through it with DEPTH-FIRST SEARCH from `start`: go as deep as you can
    down one path, then come back and try the next neighbour. Visit neighbours
    in the order they are listed, and never visit a node twice.

    Parameters
    ----------
    graph (Dict): node -> list of neighbours.
    start: the node to start from.

    Returns
    -------
    List: nodes in the order DFS first visits them.

    Examples
    --------
    Example 1
        Input:  graph = {0: [1, 2], 1: [3], 2: [3], 3: []}, start = 0
        Output: [0, 1, 3, 2]
    Example 2
        Input:  graph = {'A': ['B', 'C'], 'B': ['D'], 'C': ['D', 'E'], 'D': [], 'E': []}, start = 'A'
        Output: ['A', 'B', 'D', 'C', 'E']

    Aim for
    -------
    O(nodes + edges) time

    Hint
    ----
    Recursion fits DFS perfectly: visit(node) marks the node, then calls visit
    on each unseen neighbour.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
