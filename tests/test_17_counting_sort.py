"""Tests for this course. Run:  pytest tests/test_17_counting_sort.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([4, 2, 2, 8, 3, 3, 1],), [1, 2, 2, 3, 3, 4, 8]),
    (([],), []),
    (([0],), [0]),
    (([5, 5, 5],), [5, 5, 5]),
    (([3, 0, 2, 0],), [0, 0, 2, 3]),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_counting_sort(args, expected):
    func = load('step_3_sorting_algorithms/17_counting_sort/easy_counting_sort.py', 'counting_sort')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19], [2, 1, 4, 3, 9, 6]), [2, 2, 2, 1, 4, 3, 3, 9, 6, 7, 19]),
    (([28, 6, 22, 8, 44, 17], [22, 28, 8, 6]), [22, 28, 8, 6, 17, 44]),
    (([1], []), [1]),
    (([3, 3, 1], [3]), [3, 3, 1]),
    (([], []), []),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_relative_sort(args, expected):
    func = load('step_3_sorting_algorithms/17_counting_sort/medium_relative_sort.py', 'relative_sort')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([1, 2, 0],), 3),
    (([3, 4, -1, 1],), 2),
    (([7, 8, 9, 11, 12],), 1),
    (([1],), 2),
    (([],), 1),
    (([2, 2],), 1),
    (([1, 2, 3, 4],), 5),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_first_missing_positive(args, expected):
    func = load('step_3_sorting_algorithms/17_counting_sort/hard_first_missing_positive.py', 'first_missing_positive')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
