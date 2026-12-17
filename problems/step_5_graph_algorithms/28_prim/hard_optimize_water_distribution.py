from typing import Any, Dict, List, Optional, Set, Tuple



def min_cost_to_supply_water(n: int, wells: List[int], pipes: List[List[int]]) -> int:
    """
    Optimize Water Distribution  [Hard]

    The problem
    -----------
    A village has n houses numbered 1 to n. Every house needs water. For each
    house you can EITHER dig a well inside it (house i costs wells[i - 1]) OR
    connect it with pipes to a house that has water. A pipe [a, b, cost] joins
    houses a and b.

    Find the cheapest way to give every house water.

    Trick: imagine an extra 'water source' node 0. Digging a well in house i is
    the same as an edge from node 0 to house i. Now it is a minimum spanning
    tree problem!

    Parameters
    ----------
    n (int): the number of houses.
    wells (List[int]): wells[i - 1] is the cost of a well in house i.
    pipes (List[List[int]]): possible pipes [house1, house2, cost].

    Returns
    -------
    int: the minimum total cost.

    Examples
    --------
    Example 1
        Input:  n = 3, wells = [1, 2, 2], pipes = [[1, 2, 1], [2, 3, 1]]
        Output: 3
    Example 2
        Input:  n = 2, wells = [1, 1], pipes = [[1, 2, 1], [1, 2, 2]]
        Output: 2

    Aim for
    -------
    O(E log E) time

    Hint
    ----
    Add a fake node 0. For each house i add an edge (0, i) with cost wells[i -
    1]. Then find the MST of the n + 1 nodes with Kruskal or Prim.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
