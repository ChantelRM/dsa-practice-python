"""Tests for this course. Run:  pytest tests/test_04_hash_tables.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([2, 7, 11, 15], 9), [0, 1]),
    (([3, 2, 4], 6), [1, 2]),
    (([3, 3], 6), [0, 1]),
    (([1, 2, 3], 7), []),
    (([-1, -2, -3, -4, -5], -8), [2, 4]),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_two_sum(args, expected):
    func = load('step_1_data_structures_part_1/04_hash_tables/easy_two_sum.py', 'two_sum')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    ((['eat', 'tea', 'tan', 'ate', 'nat', 'bat'],), [['bat'], ['nat', 'tan'], ['ate', 'eat', 'tea']]),
    (([''],), [['']]),
    ((['a'],), [['a']]),
    (([],), []),
    ((['ab', 'ba', 'abc'],), [['ab', 'ba'], ['abc']]),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_group_anagrams(args, expected):
    func = load('step_1_data_structures_part_1/04_hash_tables/medium_group_anagrams.py', 'group_anagrams')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, 'sorted2')


CASES_HARD = [
    (([1, 1, 1], 2), 2),
    (([1, 2, 3], 3), 2),
    (([1, -1, 0], 0), 3),
    (([], 0), 0),
    (([3, 4, 7, 2, -3, 1, 4, 2], 7), 4),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_subarray_sum_equals_k(args, expected):
    func = load('step_1_data_structures_part_1/04_hash_tables/hard_subarray_sum_equals_k.py', 'subarray_sum_k')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
