"""Tests for this course. Run:  pytest tests/test_33_interview_pack_05.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (('anagram', 'nagaram'), True),
    (('rat', 'car'), False),
    (('', ''), True),
    (('a', 'ab'), False),
    (('aab', 'abb'), False),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_valid_anagram(args, expected):
    func = load('step_6_interview_practice/33_interview_pack_05/easy_valid_anagram.py', 'is_anagram')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (('babad',), 3),
    (('cbbd',), 2),
    (('a',), 1),
    (('forgeeksskeegfor',), 10),
    (('',), 0),
    (('abc',), 1),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_longest_palindromic_substring_length(args, expected):
    func = load('step_6_interview_practice/33_interview_pack_05/medium_longest_palindromic_substring_length.py', 'longest_palindrome_length')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (('aa', 'a'), False),
    (('aa', 'a*'), True),
    (('ab', '.*'), True),
    (('aab', 'c*a*b'), True),
    (('mississippi', 'mis*is*p*.'), False),
    (('', 'a*'), True),
    (('', ''), True),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_regular_expression_matching(args, expected):
    func = load('step_6_interview_practice/33_interview_pack_05/hard_regular_expression_matching.py', 'is_match')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
