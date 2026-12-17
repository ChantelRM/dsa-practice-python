from typing import Any, Dict, List, Optional, Set, Tuple



def shortest_distances(graph: Dict[int, List[Tuple[int, int]]], source: int) -> Dict[int, int]:
    """
    Shortest Distances From a Node  [Easy]

    The problem
    -----------
    A road map is given as a dictionary: graph[a] is a list of (b, w) pairs
    meaning there is a ONE-WAY road from a to b of length w. All lengths are
    positive.

    Use DIJKSTRA's algorithm to find the shortest distance from `source` to
    every town.

    Parameters
    ----------
    graph (Dict[int, List[Tuple[int, int]]]): town -> list of (neighbour, road
        length).
    source (int): the starting town.

    Returns
    -------
    Dict[int, int]: town -> shortest distance. Towns you cannot reach are not in
    the dictionary.

    Examples
    --------
    Example 1
        Input:  graph = {0: [(1, 4), (2, 1)], 1: [(3, 1)], 2: [(1, 2), (3, 5)], 3: []}, source = 0
        Output: {0: 0, 2: 1, 1: 3, 3: 4}
    Example 2
        Input:  graph = {0: []}, source = 0
        Output: {0: 0}

    Aim for
    -------
    O((V + E) log V) time

    Hint
    ----
    Keep a min-heap of (distance, town). Always pop the closest unfinished town:
    its distance is final. Then offer new distances to its neighbours.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
