"""Tests for this course. Run:  pytest tests/test_35_interview_pack_07.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    ((1,), ['1']),
    ((3,), ['1', '2', 'Fizz']),
    ((5,), ['1', '2', 'Fizz', '4', 'Buzz']),
    ((15,), ['1', '2', 'Fizz', '4', 'Buzz', 'Fizz', '7', '8', 'Fizz', 'Buzz', '11', 'Fizz', '13', '14', 'FizzBuzz']),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_fizzbuzz(args, expected):
    func = load('step_6_interview_practice/35_interview_pack_07/easy_fizzbuzz.py', 'fizz_buzz')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([[1, 2, 3], [4, 5, 6], [7, 8, 9]],), [[7, 4, 1], [8, 5, 2], [9, 6, 3]]),
    (([[1]],), [[1]]),
    (([[1, 2], [3, 4]],), [[3, 1], [4, 2]]),
    (([[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]],), [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_rotate_image(args, expected):
    func = load('step_6_interview_practice/35_interview_pack_07/medium_rotate_image.py', 'rotate_matrix')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([[1, 1], [2, 2], [3, 3]],), 3),
    (([[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]],), 4),
    (([[0, 0]],), 1),
    (([[0, 0], [1, 1]],), 2),
    (([],), 0),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_max_points_on_a_line(args, expected):
    func = load('step_6_interview_practice/35_interview_pack_07/hard_max_points_on_a_line.py', 'max_points')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
