"""Tests for this course. Run:  pytest tests/test_14_merge_sort.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([1, 3, 5], [2, 4, 6]), [1, 2, 3, 4, 5, 6]),
    (([], [1]), [1]),
    (([1, 1], [1]), [1, 1, 1]),
    (([], []), []),
    (([1, 2, 3], [7, 8]), [1, 2, 3, 7, 8]),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_merge_two_sorted_lists(args, expected):
    func = load('step_3_sorting_algorithms/14_merge_sort/easy_merge_two_sorted_lists.py', 'merge_sorted')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([5, 2, 9, 1, 5, 6],), [1, 2, 5, 5, 6, 9]),
    (([],), []),
    (([1],), [1]),
    (([3, 2, 1],), [1, 2, 3]),
    (([-1, -5, 0],), [-5, -1, 0]),
    (([4, 4, 4],), [4, 4, 4]),
    (([9, 8, 7, 6, 5, 4, 3, 2, 1, 0],), [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_merge_sort(args, expected):
    func = load('step_3_sorting_algorithms/14_merge_sort/medium_merge_sort.py', 'merge_sort')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([2, 4, 1, 3, 5],), 3),
    (([5, 4, 3, 2, 1],), 10),
    (([1, 2, 3],), 0),
    (([],), 0),
    (([1, 1, 1],), 0),
    (([3, 1, 2],), 2),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_count_inversions(args, expected):
    func = load('step_3_sorting_algorithms/14_merge_sort/hard_count_inversions.py', 'count_inversions')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
