"""Tests for this course. Run:  pytest tests/test_26_topological_sort.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    ((4, [[0, 1], [0, 2], [1, 3], [2, 3]]), [0, 1, 2, 3]),
    ((3, []), [0, 1, 2]),
    ((3, [[2, 1], [1, 0]]), [2, 1, 0]),
    ((2, [[0, 1], [1, 0]]), []),
    ((0, []), []),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_topological_order(args, expected):
    func = load('step_5_graph_algorithms/26_topological_sort/easy_topological_order.py', 'topo_sort')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    ((3, [[1, 3], [2, 3]]), 2),
    ((3, [[1, 2], [2, 3], [3, 1]]), -1),
    ((1, []), 1),
    ((4, [[2, 1], [3, 1], [1, 4]]), 3),
    ((3, []), 1),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_parallel_courses(args, expected):
    func = load('step_5_graph_algorithms/26_topological_sort/medium_parallel_courses.py', 'minimum_semesters')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    ((['wrt', 'wrf', 'er', 'ett', 'rftt'],), 'wertf'),
    ((['z', 'x'],), 'zx'),
    ((['z', 'x', 'z'],), ''),
    ((['abc', 'ab'],), ''),
    ((['a'],), 'a'),
    ((['ab', 'ac'],), 'abc'),
    (([],), ''),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_alien_dictionary(args, expected):
    func = load('step_5_graph_algorithms/26_topological_sort/hard_alien_dictionary.py', 'alien_order')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
