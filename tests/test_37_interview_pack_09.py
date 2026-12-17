"""Tests for this course. Run:  pytest tests/test_37_interview_pack_09.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (('the sky is blue',), 'blue is sky the'),
    (('  hello world  ',), 'world hello'),
    (('a good   example',), 'example good a'),
    (('',), ''),
    (('one',), 'one'),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_reverse_words_in_a_string(args, expected):
    func = load('step_6_interview_practice/37_interview_pack_09/easy_reverse_words_in_a_string.py', 'reverse_words')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (('3[a]2[bc]',), 'aaabcbc'),
    (('3[a2[c]]',), 'accaccacc'),
    (('2[abc]3[cd]ef',), 'abcabccdcdcdef'),
    (('abc',), 'abc'),
    (('',), ''),
    (('10[x]',), 'xxxxxxxxxx'),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_decode_string(args, expected):
    func = load('step_6_interview_practice/37_interview_pack_09/medium_decode_string.py', 'decode_string')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (('1 + 1',), 2),
    ((' 2-1 + 2 ',), 3),
    (('(1+(4+5+2)-3)+(6+8)',), 23),
    (('-(2+3)',), -5),
    (('2147483647',), 2147483647),
    (('10-(2-3)',), 11),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_basic_calculator(args, expected):
    func = load('step_6_interview_practice/37_interview_pack_09/hard_basic_calculator.py', 'calculate')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
