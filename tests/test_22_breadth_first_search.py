"""Tests for this course. Run:  pytest tests/test_22_breadth_first_search.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (({0: [1, 2], 1: [3], 2: [3], 3: []}, 0), [0, 1, 2, 3]),
    (({'A': ['B', 'C'], 'B': ['D'], 'C': ['D', 'E'], 'D': [], 'E': []}, 'A'), ['A', 'B', 'C', 'D', 'E']),
    (({1: [2], 2: [1]}, 1), [1, 2]),
    (({1: [], 2: [1]}, 1), [1]),
    (({0: [1], 1: [2], 2: [0]}, 1), [1, 2, 0]),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_bfs_visit_order(args, expected):
    func = load('step_5_graph_algorithms/22_breadth_first_search/easy_bfs_visit_order.py', 'bfs_order')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([[0, 1], [1, 0]],), 2),
    (([[0, 0, 0], [1, 1, 0], [1, 1, 0]],), 4),
    (([[1, 0, 0], [1, 1, 0], [1, 1, 0]],), -1),
    (([[0]],), 1),
    (([[0, 0], [1, 0]],), 2),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_shortest_path_in_a_binary_matrix(args, expected):
    func = load('step_5_graph_algorithms/22_breadth_first_search/medium_shortest_path_in_a_binary_matrix.py', 'shortest_path_binary_matrix')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    ((['0201', '0101', '0102', '1212', '2002'], '0202'), 6),
    ((['8888'], '0009'), 1),
    ((['8887', '8889', '8878', '8898', '8788', '8988', '7888', '9888'], '8888'), -1),
    ((['0000'], '8888'), -1),
    (([], '0000'), 0),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_open_the_lock(args, expected):
    func = load('step_5_graph_algorithms/22_breadth_first_search/hard_open_the_lock.py', 'open_lock')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
