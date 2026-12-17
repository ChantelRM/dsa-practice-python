from typing import Any, Dict, List, Optional, Set, Tuple



def topo_sort(n: int, edges: List[List[int]]) -> List[int]:
    """
    Topological Order  [Easy]

    The problem
    -----------
    There are n tasks numbered 0 to n-1. Each pair [a, b] means task a must be
    done BEFORE task b.

    Return an order to do all tasks that obeys every rule (a 'topological
    order'). To make the answer the same for everyone: whenever several tasks
    are ready, pick the one with the SMALLEST number first.

    Parameters
    ----------
    n (int): the number of tasks.
    edges (List[List[int]]): pairs [a, b] meaning a must come before b.

    Returns
    -------
    List[int]: the order of tasks. If the rules contain a cycle (so no order
    exists), return an empty list.

    Examples
    --------
    Example 1
        Input:  n = 4, edges = [[0, 1], [0, 2], [1, 3], [2, 3]]
        Output: [0, 1, 2, 3]
    Example 2
        Input:  n = 3, edges = []
        Output: [0, 1, 2]

    Aim for
    -------
    O((V + E) log V) time

    Hint
    ----
    Kahn's algorithm: count how many rules point INTO each task (its
    'indegree'). Tasks with 0 are ready. Do one, then lower the count of the
    tasks that were waiting for it.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
