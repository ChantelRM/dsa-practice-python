"""Tests for this course. Run:  pytest tests/test_36_interview_pack_08.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([-1, 0, 3, 5, 9, 12], 9), 4),
    (([-1, 0, 3, 5, 9, 12], 2), -1),
    (([], 1), -1),
    (([5], 5), 0),
    (([1, 3], 3), 1),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_binary_search(args, expected):
    func = load('step_6_interview_practice/36_interview_pack_08/easy_binary_search.py', 'binary_search')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([4, 5, 6, 7, 0, 1, 2], 0), 4),
    (([4, 5, 6, 7, 0, 1, 2], 3), -1),
    (([1], 0), -1),
    (([1], 1), 0),
    (([3, 1], 1), 1),
    (([5, 1, 3], 5), 0),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_search_in_a_rotated_sorted_array(args, expected):
    func = load('step_6_interview_practice/36_interview_pack_08/medium_search_in_a_rotated_sorted_array.py', 'search_rotated')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([7, 2, 5, 10, 8], 2), 18),
    (([1, 2, 3, 4, 5], 2), 9),
    (([1, 4, 4], 3), 4),
    (([5], 1), 5),
    (([1, 2, 3, 4, 5], 5), 5),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_split_array_largest_sum(args, expected):
    func = load('step_6_interview_practice/36_interview_pack_08/hard_split_array_largest_sum.py', 'split_array')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
