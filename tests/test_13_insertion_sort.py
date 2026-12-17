"""Tests for this course. Run:  pytest tests/test_13_insertion_sort.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([5, 2, 9, 1, 5, 6],), [1, 2, 5, 5, 6, 9]),
    (([],), []),
    (([1],), [1]),
    (([3, 2, 1],), [1, 2, 3]),
    (([-1, -5, 0],), [-5, -1, 0]),
    (([4, 4, 4],), [4, 4, 4]),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_insertion_sort(args, expected):
    func = load('step_3_sorting_algorithms/13_insertion_sort/easy_insertion_sort.py', 'insertion_sort')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([4, 2, 1, 3],), [1, 2, 3, 4]),
    (([-1, 5, 3, 4, 0],), [-1, 0, 3, 4, 5]),
    (([],), []),
    (([1],), [1]),
    (([2, 2, 1],), [1, 2, 2]),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_insertion_sort_a_linked_list(args, expected):
    func = load('step_3_sorting_algorithms/13_insertion_sort/medium_insertion_sort_a_linked_list.py', 'insertion_sort_list')
    result = func(*convert_args(args, ('ll',)))
    check(convert_out(result, 'll'), expected, None)


CASES_HARD = [
    (([5, 2, 6, 1],), [2, 1, 1, 0]),
    (([-1],), [0]),
    (([-1, -1],), [0, 0]),
    (([],), []),
    (([3, 2, 1],), [2, 1, 0]),
    (([1, 2, 3],), [0, 0, 0]),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_count_of_smaller_numbers_after_self(args, expected):
    func = load('step_3_sorting_algorithms/13_insertion_sort/hard_count_of_smaller_numbers_after_self.py', 'count_smaller')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
