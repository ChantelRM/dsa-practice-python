"""Tests for this course. Run:  pytest tests/test_40_coding_problems_vol_1.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    ((123,), 321),
    ((-123,), -321),
    ((120,), 21),
    ((0,), 0),
    ((1534236469,), 0),
    ((-2147483412,), -2143847412),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_reverse_integer(args, expected):
    func = load('step_6_interview_practice/40_coding_problems_vol_1/easy_reverse_integer.py', 'reverse_integer')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (('42',), 42),
    (('   -42',), -42),
    (('4193 with words',), 4193),
    (('words and 987',), 0),
    (('-91283472332',), -2147483648),
    (('+1',), 1),
    (('',), 0),
    (('91283472332',), 2147483647),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_string_to_integer_atoi(args, expected):
    func = load('step_6_interview_practice/40_coding_problems_vol_1/medium_string_to_integer_atoi.py', 'string_to_integer')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    ((123,), 'One Hundred Twenty Three'),
    ((12345,), 'Twelve Thousand Three Hundred Forty Five'),
    ((0,), 'Zero'),
    ((1000000,), 'One Million'),
    ((1234567,), 'One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven'),
    ((100,), 'One Hundred'),
    ((1000,), 'One Thousand'),
    ((1000010,), 'One Million Ten'),
    ((2147483647,), 'Two Billion One Hundred Forty Seven Million Four Hundred Eighty Three Thousand Six Hundred Forty Seven'),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_integer_to_english_words(args, expected):
    func = load('step_6_interview_practice/40_coding_problems_vol_1/hard_integer_to_english_words.py', 'number_to_words')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
