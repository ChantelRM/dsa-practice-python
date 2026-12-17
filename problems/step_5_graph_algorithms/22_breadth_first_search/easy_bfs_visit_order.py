from typing import Any, Dict, List, Optional, Set, Tuple



def bfs_order(graph: Dict[Any, List[Any]], start: Any) -> List[Any]:
    """
    BFS Visit Order  [Easy]

    The problem
    -----------
    A graph is given as a dictionary: each key is a node and its value is the
    list of neighbours you can walk to.

    Walk through the graph with BREADTH-FIRST SEARCH starting at `start`: visit
    the start, then all its neighbours, then all THEIR neighbours, and so on.
    Visit neighbours in the order they are listed. Never visit a node twice.

    Parameters
    ----------
    graph (Dict): node -> list of neighbours.
    start: the node to start from.

    Returns
    -------
    List: the nodes in the order BFS visits them. Nodes that cannot be reached
    are not included.

    Examples
    --------
    Example 1
        Input:  graph = {0: [1, 2], 1: [3], 2: [3], 3: []}, start = 0
        Output: [0, 1, 2, 3]
    Example 2
        Input:  graph = {'A': ['B', 'C'], 'B': ['D'], 'C': ['D', 'E'], 'D': [], 'E': []}, start = 'A'
        Output: ['A', 'B', 'C', 'D', 'E']

    Aim for
    -------
    O(nodes + edges) time

    Hint
    ----
    Use a queue (collections.deque). Take a node from the front, then add its
    unseen neighbours to the back. Keep a 'seen' set.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
