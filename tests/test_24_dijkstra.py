"""Tests for this course. Run:  pytest tests/test_24_dijkstra.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (({0: [(1, 4), (2, 1)], 1: [(3, 1)], 2: [(1, 2), (3, 5)], 3: []}, 0), {0: 0, 2: 1, 1: 3, 3: 4}),
    (({0: []}, 0), {0: 0}),
    (({0: [(1, 5)], 1: [], 2: [(0, 1)]}, 0), {0: 0, 1: 5}),
    (({0: [(1, 1)], 1: [(0, 1)]}, 1), {1: 0, 0: 1}),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_shortest_distances_from_a_node(args, expected):
    func = load('step_5_graph_algorithms/24_dijkstra/easy_shortest_distances_from_a_node.py', 'shortest_distances')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2), 2),
    (([[1, 2, 1]], 2, 1), 1),
    (([[1, 2, 1]], 2, 2), -1),
    (([[1, 2, 1], [2, 3, 2], [1, 3, 4]], 3, 1), 3),
    (([], 1, 1), 0),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_network_delay_time(args, expected):
    func = load('step_5_graph_algorithms/24_dijkstra/medium_network_delay_time.py', 'network_delay_time')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([[1, 2, 2], [3, 8, 2], [5, 3, 5]],), 2),
    (([[1, 2, 3], [3, 8, 4], [5, 3, 5]],), 1),
    (([[1, 2, 1, 1, 1], [1, 2, 1, 2, 1], [1, 2, 1, 2, 1], [1, 2, 1, 2, 1], [1, 1, 1, 2, 1]],), 0),
    (([[5]],), 0),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_path_with_minimum_effort(args, expected):
    func = load('step_5_graph_algorithms/24_dijkstra/hard_path_with_minimum_effort.py', 'minimum_effort_path')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
