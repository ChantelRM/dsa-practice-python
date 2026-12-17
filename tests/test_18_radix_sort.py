"""Tests for this course. Run:  pytest tests/test_18_radix_sort.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([170, 45, 75, 90, 802, 24, 2, 66],), [2, 24, 45, 66, 75, 90, 170, 802]),
    (([],), []),
    (([5],), [5]),
    (([100, 10, 1],), [1, 10, 100]),
    (([3, 3, 1],), [1, 3, 3]),
    (([0, 0],), [0, 0]),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_radix_sort(args, expected):
    func = load('step_3_sorting_algorithms/18_radix_sort/easy_radix_sort.py', 'radix_sort')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([3, 6, 9, 1],), 3),
    (([10],), 0),
    (([1, 1, 1],), 0),
    (([1, 10000000],), 9999999),
    (([100, 3, 2, 1],), 97),
    (([],), 0),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_maximum_gap(args, expected):
    func = load('step_3_sorting_algorithms/18_radix_sort/medium_maximum_gap.py', 'maximum_gap')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([170, -45, 75, -90, 802, 24, 2, 66],), [-90, -45, 2, 24, 66, 75, 170, 802]),
    (([],), []),
    (([-1],), [-1]),
    (([-3, -1, -2],), [-3, -2, -1]),
    (([0, 0, 5, -5],), [-5, 0, 0, 5]),
    (([-100, 100, -10, 10],), [-100, -10, 10, 100]),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_radix_sort_with_negatives(args, expected):
    func = load('step_3_sorting_algorithms/18_radix_sort/hard_radix_sort_with_negatives.py', 'radix_sort_with_negatives')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
