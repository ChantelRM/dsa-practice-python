from typing import Any, Dict, List, Optional, Set, Tuple



def minimum_semesters(n: int, relations: List[List[int]]) -> int:
    """
    Parallel Courses  [Medium]

    The problem
    -----------
    There are n courses numbered 1 to n. Each pair [a, b] means you must finish
    course a BEFORE you can start course b.

    In one semester you can take ANY number of courses, as long as you already
    finished all their prerequisites in earlier semesters.

    What is the smallest number of semesters needed to finish every course?

    Parameters
    ----------
    n (int): the number of courses (numbered 1 to n).
    relations (List[List[int]]): pairs [a, b] meaning a comes before b.

    Returns
    -------
    int: the minimum number of semesters, or -1 if the rules contain a cycle
    (impossible).

    Examples
    --------
    Example 1
        Input:  n = 3, relations = [[1, 3], [2, 3]]
        Output: 2
    Example 2
        Input:  n = 3, relations = [[1, 2], [2, 3], [3, 1]]
        Output: -1

    Aim for
    -------
    O(V + E) time

    Hint
    ----
    Do Kahn's algorithm in LAYERS: all courses that are ready right now are
    taken in the same semester. The number of layers is the answer.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
