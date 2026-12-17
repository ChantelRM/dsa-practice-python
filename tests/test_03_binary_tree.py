"""Tests for this course. Run:  pytest tests/test_03_binary_tree.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([3, 9, 20, None, None, 15, 7],), 3),
    (([],), 0),
    (([1],), 1),
    (([1, 2, None, 3],), 3),
    (([1, None, 2],), 2),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_maximum_depth_of_a_binary_tree(args, expected):
    func = load('step_1_data_structures_part_1/03_binary_tree/easy_maximum_depth_of_a_binary_tree.py', 'max_depth')
    result = func(*convert_args(args, ('tree',)))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([3, 9, 20, None, None, 15, 7],), [[3], [9, 20], [15, 7]]),
    (([],), []),
    (([1],), [[1]]),
    (([1, 2, 3, 4, 5],), [[1], [2, 3], [4, 5]]),
    (([1, 2, None, 3],), [[1], [2], [3]]),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_level_order_traversal(args, expected):
    func = load('step_1_data_structures_part_1/03_binary_tree/medium_level_order_traversal.py', 'level_order')
    result = func(*convert_args(args, ('tree',)))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([1, 2, 3],), 6),
    (([-10, 9, 20, None, None, 15, 7],), 42),
    (([-3],), -3),
    (([2, -1],), 2),
    (([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1],), 48),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_binary_tree_maximum_path_sum(args, expected):
    func = load('step_1_data_structures_part_1/03_binary_tree/hard_binary_tree_maximum_path_sum.py', 'max_path_sum')
    result = func(*convert_args(args, ('tree',)))
    check(convert_out(result, None), expected, None)
