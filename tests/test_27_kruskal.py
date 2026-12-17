"""Tests for this course. Run:  pytest tests/test_27_kruskal.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([[1, 2], [1, 3], [2, 3]],), [2, 3]),
    (([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]],), [1, 4]),
    (([[1, 2], [1, 2]],), [1, 2]),
    (([[1, 2], [2, 3], [1, 3]],), [1, 3]),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_redundant_connection(args, expected):
    func = load('step_5_graph_algorithms/27_kruskal/easy_redundant_connection.py', 'find_redundant_connection')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    ((4, [[0, 1, 1], [1, 2, 2], [0, 2, 3], [2, 3, 4]]), 7),
    ((3, [[0, 1, 5]]), -1),
    ((1, []), 0),
    ((4, [[0, 1, 10], [0, 2, 6], [0, 3, 5], [1, 3, 15], [2, 3, 4]]), 19),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_minimum_spanning_tree_weight_kruskal(args, expected):
    func = load('step_5_graph_algorithms/27_kruskal/medium_minimum_spanning_tree_weight_kruskal.py', 'kruskal_mst_weight')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]],), 20),
    (([[3, 12], [-2, 5], [-4, 1]],), 18),
    (([[0, 0]],), 0),
    (([[0, 0], [1, 1]],), 2),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_min_cost_to_connect_all_points(args, expected):
    func = load('step_5_graph_algorithms/27_kruskal/hard_min_cost_to_connect_all_points.py', 'min_cost_connect_points')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
