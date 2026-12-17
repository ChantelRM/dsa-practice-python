"""Tests for this course. Run:  pytest tests/test_32_interview_pack_04.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([-2, 1, -3, 4, -1, 2, 1, -5, 4],), 6),
    (([1],), 1),
    (([5, 4, -1, 7, 8],), 23),
    (([-3, -1, -2],), -1),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_maximum_subarray(args, expected):
    func = load('step_6_interview_practice/32_interview_pack_04/easy_maximum_subarray.py', 'max_subarray')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([[1, 3], [2, 6], [8, 10], [15, 18]],), [[1, 6], [8, 10], [15, 18]]),
    (([[1, 4], [4, 5]],), [[1, 5]]),
    (([[1, 4], [0, 4]],), [[0, 4]]),
    (([],), []),
    (([[1, 4], [2, 3]],), [[1, 4]]),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_merge_intervals(args, expected):
    func = load('step_6_interview_practice/32_interview_pack_04/medium_merge_intervals.py', 'merge_intervals')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([[0, 30], [5, 10], [15, 20]],), 2),
    (([[7, 10], [2, 4]],), 1),
    (([],), 0),
    (([[1, 5], [2, 6], [3, 7]],), 3),
    (([[1, 2], [2, 3]],), 1),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_meeting_rooms_ii(args, expected):
    func = load('step_6_interview_practice/32_interview_pack_04/hard_meeting_rooms_ii.py', 'min_meeting_rooms')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
