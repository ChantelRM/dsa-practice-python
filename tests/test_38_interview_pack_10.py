"""Tests for this course. Run:  pytest tests/test_38_interview_pack_10.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([1, 2, 3],), [1, 2, 4]),
    (([9, 9],), [1, 0, 0]),
    (([0],), [1]),
    (([4, 3, 2, 9],), [4, 3, 3, 0]),
    (([1, 9, 9],), [2, 0, 0]),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_plus_one(args, expected):
    func = load('step_6_interview_practice/38_interview_pack_10/easy_plus_one.py', 'plus_one')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([2, 3, 1, 1, 4],), True),
    (([3, 2, 1, 0, 4],), False),
    (([0],), True),
    (([2, 0],), True),
    (([1, 0, 1],), False),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_jump_game(args, expected):
    func = load('step_6_interview_practice/38_interview_pack_10/medium_jump_game.py', 'can_jump')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([1, 0, 2],), 5),
    (([1, 2, 2],), 4),
    (([1],), 1),
    (([1, 3, 2, 2, 1],), 7),
    (([],), 0),
    (([3, 2, 1],), 6),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_candy(args, expected):
    func = load('step_6_interview_practice/38_interview_pack_10/hard_candy.py', 'min_candies')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
