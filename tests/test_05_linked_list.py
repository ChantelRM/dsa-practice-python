"""Tests for this course. Run:  pytest tests/test_05_linked_list.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([1, 2, 3, 4, 5],), [5, 4, 3, 2, 1]),
    (([],), []),
    (([1],), [1]),
    (([1, 2],), [2, 1]),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_reverse_a_linked_list(args, expected):
    func = load('step_1_data_structures_part_1/05_linked_list/easy_reverse_a_linked_list.py', 'reverse_list')
    result = func(*convert_args(args, ('ll',)))
    check(convert_out(result, 'll'), expected, None)


CASES_MEDIUM = [
    (([1, 2, 3, 4, 5], 2), [1, 2, 3, 5]),
    (([1], 1), []),
    (([1, 2], 1), [1]),
    (([1, 2], 2), [2]),
    (([1, 2, 3], 3), [2, 3]),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_remove_nth_node_from_end(args, expected):
    func = load('step_1_data_structures_part_1/05_linked_list/medium_remove_nth_node_from_end.py', 'remove_nth_from_end')
    result = func(*convert_args(args, ('ll', None)))
    check(convert_out(result, 'll'), expected, None)


CASES_HARD = [
    (([[1, 4, 5], [1, 3, 4], [2, 6]],), [1, 1, 2, 3, 4, 4, 5, 6]),
    (([],), []),
    (([[]],), []),
    (([[1], [0]],), [0, 1]),
    (([[], [5], []],), [5]),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_merge_k_sorted_lists(args, expected):
    func = load('step_1_data_structures_part_1/05_linked_list/hard_merge_k_sorted_lists.py', 'merge_k_lists')
    result = func(*convert_args(args, ('lls',)))
    check(convert_out(result, 'll'), expected, None)
