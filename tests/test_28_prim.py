"""Tests for this course. Run:  pytest tests/test_28_prim.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([[0, 2, 0, 6, 0], [2, 0, 3, 8, 5], [0, 3, 0, 0, 7], [6, 8, 0, 0, 9], [0, 5, 7, 9, 0]],), 16),
    (([[0]],), 0),
    (([[0, 4], [4, 0]],), 4),
    (([[0, 1, 3], [1, 0, 1], [3, 1, 0]],), 2),
    (([],), 0),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_prim_s_mst_from_a_matrix(args, expected):
    func = load('step_5_graph_algorithms/28_prim/easy_prim_s_mst_from_a_matrix.py', 'prim_matrix')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    ((3, [[1, 2, 5], [1, 3, 6], [2, 3, 1]]), 6),
    ((4, [[1, 2, 3], [3, 4, 4]]), -1),
    ((1, []), 0),
    ((3, [[1, 2, 2], [2, 3, 2], [1, 3, 1]]), 3),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_connecting_cities_with_minimum_cost(args, expected):
    func = load('step_5_graph_algorithms/28_prim/medium_connecting_cities_with_minimum_cost.py', 'minimum_cost_connect')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    ((3, [1, 2, 2], [[1, 2, 1], [2, 3, 1]]), 3),
    ((2, [1, 1], [[1, 2, 1], [1, 2, 2]]), 2),
    ((1, [5], []), 5),
    ((3, [10, 1, 10], [[1, 2, 2], [2, 3, 2]]), 5),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_optimize_water_distribution(args, expected):
    func = load('step_5_graph_algorithms/28_prim/hard_optimize_water_distribution.py', 'min_cost_to_supply_water')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
