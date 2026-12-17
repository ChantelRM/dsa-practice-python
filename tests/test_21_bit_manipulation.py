"""Tests for this course. Run:  pytest tests/test_21_bit_manipulation.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    ((0,), 0),
    ((7,), 3),
    ((8,), 1),
    ((255,), 8),
    ((1023,), 10),
    ((1,), 1),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_count_the_1_bits(args, expected):
    func = load('step_4_recursion_dp_bits/21_bit_manipulation/easy_count_the_1_bits.py', 'count_set_bits')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([2, 2, 3, 2],), 3),
    (([0, 1, 0, 1, 0, 1, 99],), 99),
    (([5],), 5),
    (([7, 7, 7, 1],), 1),
    (([4, 4, 4, 9, 9, 9, 6],), 6),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_single_number_ii(args, expected):
    func = load('step_4_recursion_dp_bits/21_bit_manipulation/medium_single_number_ii.py', 'single_number_ii')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([3, 10, 5, 25, 2, 8],), 28),
    (([0],), 0),
    (([14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70],), 127),
    (([1, 2],), 3),
    (([8, 10, 2],), 10),
    (([],), 0),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_maximum_xor_of_two_numbers(args, expected):
    func = load('step_4_recursion_dp_bits/21_bit_manipulation/hard_maximum_xor_of_two_numbers.py', 'find_max_xor')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
