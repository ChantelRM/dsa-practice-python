from typing import Any, Dict, List, Optional, Set, Tuple



def find_cheapest_price(n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
    """
    Cheapest Flights Within K Stops  [Hard]

    The problem
    -----------
    There are n cities. Each flight [a, b, price] goes from city a to city b for
    the given price.

    Find the CHEAPEST price to travel from `src` to `dst` using at most `k`
    stops in between. (k = 0 means a direct flight only. A route with k stops
    has k + 1 flights.)

    Parameters
    ----------
    n (int): the number of cities.
    flights (List[List[int]]): directed flights [from, to, price].
    src (int): the starting city.
    dst (int): the destination city.
    k (int): the maximum number of stops.

    Returns
    -------
    int: the cheapest price, or -1 if no route fits within k stops.

    Examples
    --------
    Example 1
        Input:  n = 4, flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], src = 0, dst = 3, k = 1
        Output: 700
    Example 2
        Input:  n = 4, flights = [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], src = 0, dst = 3, k = 0
        Output: -1

    Aim for
    -------
    O(k * E) time

    Hint
    ----
    Bellman-Ford normally runs n - 1 rounds, because a path can have up to n - 1
    edges. Here you only allow k + 1 edges, so run only k + 1 rounds. Read from
    the OLD costs and write to a NEW copy each round.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
