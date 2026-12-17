"""Tests for this course. Run:  pytest tests/test_15_quick_sort.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([5, 2, 9, 1, 5, 6],), [1, 2, 5, 5, 6, 9]),
    (([],), []),
    (([1],), [1]),
    (([3, 2, 1],), [1, 2, 3]),
    (([-1, -5, 0],), [-5, -1, 0]),
    (([4, 4, 4],), [4, 4, 4]),
    (([3, 3, 1, 1, 2, 2],), [1, 1, 2, 2, 3, 3]),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_quick_sort(args, expected):
    func = load('step_3_sorting_algorithms/15_quick_sort/easy_quick_sort.py', 'quick_sort')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([3, 2, 1, 5, 6, 4], 2), 5),
    (([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4),
    (([1], 1), 1),
    (([2, 1], 2), 1),
    (([5, 5, 4], 2), 5),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_kth_largest_element(args, expected):
    func = load('step_3_sorting_algorithms/15_quick_sort/medium_kth_largest_element.py', 'find_kth_largest')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([10, 2],), '210'),
    (([3, 30, 34, 5, 9],), '9534330'),
    (([0, 0],), '0'),
    (([1],), '1'),
    (([],), ''),
    (([824, 8247],), '8248247'),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_largest_number(args, expected):
    func = load('step_3_sorting_algorithms/15_quick_sort/hard_largest_number.py', 'largest_number')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
