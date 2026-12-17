from typing import Any, Dict, List, Optional, Set, Tuple



def can_finish(num_courses: int, prerequisites: List[List[int]]) -> bool:
    """
    Course Schedule (Can You Finish?)  [Medium]

    The problem
    -----------
    You must take `num_courses` courses, numbered 0 to num_courses - 1. A pair
    [a, b] means: to take course a you must FIRST take course b.

    Is it possible to finish all courses? It is NOT possible if the rules form a
    circle (A needs B, B needs A).

    Parameters
    ----------
    num_courses (int): how many courses.
    prerequisites (List[List[int]]): pairs [course, must_take_first].

    Returns
    -------
    bool: True if all courses can be finished, otherwise False.

    Examples
    --------
    Example 1
        Input:  num_courses = 2, prerequisites = [[1, 0]]
        Output: True
    Example 2
        Input:  num_courses = 2, prerequisites = [[1, 0], [0, 1]]
        Output: False

    Aim for
    -------
    O(courses + prerequisites) time

    Hint
    ----
    This is 'does the graph have a cycle?'. In DFS give each node a colour:
    unvisited, in-progress, done. Meeting an in-progress node again means a
    cycle.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
