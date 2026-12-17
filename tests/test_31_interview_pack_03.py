"""Tests for this course. Run:  pytest tests/test_31_interview_pack_03.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([0, 1, 0, 3, 12],), [1, 3, 12, 0, 0]),
    (([0],), [0]),
    (([1, 2],), [1, 2]),
    (([0, 0, 1],), [1, 0, 0]),
    (([],), []),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_move_zeroes(args, expected):
    func = load('step_6_interview_practice/31_interview_pack_03/easy_move_zeroes.py', 'move_zeroes')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([-1, 0, 1, 2, -1, -4],), [[-1, -1, 2], [-1, 0, 1]]),
    (([0, 1, 1],), []),
    (([0, 0, 0],), [[0, 0, 0]]),
    (([],), []),
    (([-2, 0, 0, 2, 2],), [[-2, 0, 2]]),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_3sum(args, expected):
    func = load('step_6_interview_practice/31_interview_pack_03/medium_3sum.py', 'three_sum')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, 'sorted2')


CASES_HARD = [
    (([1, 3], [2]), 2.0),
    (([1, 2], [3, 4]), 2.5),
    (([], [1]), 1.0),
    (([0, 0], [0, 0]), 0.0),
    (([], [2, 3]), 2.5),
    (([1, 2, 3], []), 2.0),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_median_of_two_sorted_arrays(args, expected):
    func = load('step_6_interview_practice/31_interview_pack_03/hard_median_of_two_sorted_arrays.py', 'find_median_sorted_arrays')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
