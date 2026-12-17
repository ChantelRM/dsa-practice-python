"""Tests for this course. Run:  pytest tests/test_25_bellman_ford.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    ((3, [[0, 1, 1], [1, 2, -1], [2, 0, -1]]), True),
    ((3, [[0, 1, 1], [1, 2, 2]]), False),
    ((1, []), False),
    ((2, [[0, 1, -5], [1, 0, 5]]), False),
    ((2, [[0, 1, -5], [1, 0, 4]]), True),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_detect_a_negative_cycle(args, expected):
    func = load('step_5_graph_algorithms/25_bellman_ford/easy_detect_a_negative_cycle.py', 'has_negative_cycle')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    ((5, [[0, 1, 6], [0, 3, 7], [1, 2, 5], [1, 3, 8], [1, 4, -4], [2, 1, -2], [3, 2, -3], [3, 4, 9], [4, 0, 2], [4, 2, 7]], 0), [0, 2, 4, 7, -2]),
    ((3, [[0, 1, 4]], 0), [0, 4, None]),
    ((1, [], 0), [0]),
    ((3, [[1, 2, -1]], 0), [0, None, None]),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_shortest_paths_with_negative_edges(args, expected):
    func = load('step_5_graph_algorithms/25_bellman_ford/medium_shortest_paths_with_negative_edges.py', 'shortest_with_negatives')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    ((4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1), 700),
    ((4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 0), -1),
    ((3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1), 200),
    ((3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0), 500),
    ((2, [], 0, 1, 0), -1),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_cheapest_flights_within_k_stops(args, expected):
    func = load('step_5_graph_algorithms/25_bellman_ford/hard_cheapest_flights_within_k_stops.py', 'find_cheapest_price')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
