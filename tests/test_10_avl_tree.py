"""Tests for this course. Run:  pytest tests/test_10_avl_tree.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([3, 9, 20, None, None, 15, 7],), True),
    (([1, 2, 2, 3, 3, None, None, 4, 4],), False),
    (([],), True),
    (([1, 2, None, 3],), False),
    (([1, 2, 3],), True),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_is_the_tree_height_balanced(args, expected):
    func = load('step_2_data_structures_part_2/10_avl_tree/easy_is_the_tree_height_balanced.py', 'is_balanced_tree')
    result = func(*convert_args(args, ('tree',)))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([-10, -3, 0, 5, 9],), [0, -10, 5, None, -3, None, 9]),
    (([1, 3],), [1, None, 3]),
    (([1],), [1]),
    (([],), []),
    (([1, 2, 3],), [2, 1, 3]),
    (([1, 2, 3, 4],), [2, 1, 3, None, None, None, 4]),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_sorted_array_to_balanced_bst(args, expected):
    func = load('step_2_data_structures_part_2/10_avl_tree/medium_sorted_array_to_balanced_bst.py', 'sorted_array_to_bst')
    result = func(*convert_args(args, None))
    check(convert_out(result, 'tree'), expected, None)


CASES_HARD = [
    (([1, 2, 3],), [2, 1, 3]),
    (([3, 2, 1],), [2, 1, 3]),
    (([10, 20, 30, 40, 50, 25],), [30, 20, 40, 10, 25, None, 50]),
    (([5],), [5]),
    (([],), []),
    (([1, 2, 3, 4, 5, 6, 7],), [4, 2, 6, 1, 3, 5, 7]),
    (([50, 40, 30, 20, 10],), [40, 20, 50, 10, 30]),
    (([2, 2, 1],), [2, 1]),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_avl_insert_with_rotations(args, expected):
    func = load('step_2_data_structures_part_2/10_avl_tree/hard_avl_insert_with_rotations.py', 'avl_insert_all')
    result = func(*convert_args(args, None))
    check(convert_out(result, 'tree'), expected, None)
