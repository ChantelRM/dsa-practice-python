"""Tests for this course. Run:  pytest tests/test_34_interview_pack_06.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (('III',), 3),
    (('LVIII',), 58),
    (('MCMXCIV',), 1994),
    (('IV',), 4),
    (('IX',), 9),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_roman_to_integer(args, expected):
    func = load('step_6_interview_practice/34_interview_pack_06/easy_roman_to_integer.py', 'roman_to_int')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([[1, 2, 3], [4, 5, 6], [7, 8, 9]],), [1, 2, 3, 6, 9, 8, 7, 4, 5]),
    (([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],), [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]),
    (([[1]],), [1]),
    (([],), []),
    (([[1], [2]],), [1, 2]),
    (([[1, 2]],), [1, 2]),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_spiral_matrix(args, expected):
    func = load('step_6_interview_practice/34_interview_pack_06/medium_spiral_matrix.py', 'spiral_order')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (('(()',), 2),
    ((')()())',), 4),
    (('',), 0),
    (('()(())',), 6),
    (('(()()',), 4),
    (('))((',), 0),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_longest_valid_parentheses(args, expected):
    func = load('step_6_interview_practice/34_interview_pack_06/hard_longest_valid_parentheses.py', 'longest_valid_parentheses')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
