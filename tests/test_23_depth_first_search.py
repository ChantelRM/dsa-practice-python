"""Tests for this course. Run:  pytest tests/test_23_depth_first_search.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (({0: [1, 2], 1: [3], 2: [3], 3: []}, 0), [0, 1, 3, 2]),
    (({'A': ['B', 'C'], 'B': ['D'], 'C': ['D', 'E'], 'D': [], 'E': []}, 'A'), ['A', 'B', 'D', 'C', 'E']),
    (({1: [2], 2: [1]}, 1), [1, 2]),
    (({1: [], 2: [1]}, 1), [1]),
    (({0: [1, 2], 1: [2], 2: [0]}, 0), [0, 1, 2]),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_dfs_visit_order(args, expected):
    func = load('step_5_graph_algorithms/23_depth_first_search/easy_dfs_visit_order.py', 'dfs_order')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    ((2, [[1, 0]]), True),
    ((2, [[1, 0], [0, 1]]), False),
    ((1, []), True),
    ((4, [[1, 0], [2, 1], [3, 2]]), True),
    ((3, [[0, 1], [1, 2], [2, 0]]), False),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_course_schedule_can_you_finish(args, expected):
    func = load('step_5_graph_algorithms/23_depth_first_search/medium_course_schedule_can_you_finish.py', 'can_finish')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([[9, 9, 4], [6, 6, 8], [2, 1, 1]],), 4),
    (([[3, 4, 5], [3, 2, 6], [2, 2, 1]],), 4),
    (([[1]],), 1),
    (([[1, 2], [4, 3]],), 4),
    (([],), 0),
    (([[7, 7], [7, 7]],), 1),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_longest_increasing_path_in_a_matrix(args, expected):
    func = load('step_5_graph_algorithms/23_depth_first_search/hard_longest_increasing_path_in_a_matrix.py', 'longest_increasing_path')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
