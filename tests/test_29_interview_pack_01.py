"""Tests for this course. Run:  pytest tests/test_29_interview_pack_01.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (('A man, a plan, a canal: Panama',), True),
    (('race a car',), False),
    ((' ',), True),
    (('0P',), False),
    (('ab_a',), True),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_valid_palindrome(args, expected):
    func = load('step_6_interview_practice/29_interview_pack_01/easy_valid_palindrome.py', 'is_palindrome')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (('abcabcbb',), 3),
    (('bbbbb',), 1),
    (('pwwkew',), 3),
    (('',), 0),
    (('abba',), 2),
    (('dvdf',), 3),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_longest_substring_without_repeating_characters(args, expected):
    func = load('step_6_interview_practice/29_interview_pack_01/medium_longest_substring_without_repeating_characters.py', 'length_of_longest_substring')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1],), 6),
    (([4, 2, 0, 3, 2, 5],), 9),
    (([],), 0),
    (([3],), 0),
    (([2, 0, 2],), 2),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_trapping_rain_water(args, expected):
    func = load('step_6_interview_practice/29_interview_pack_01/hard_trapping_rain_water.py', 'trap')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
