"""Tests for this course. Run:  pytest tests/test_16_heap_sort.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([5, 2, 9, 1, 5, 6],), [1, 2, 5, 5, 6, 9]),
    (([],), []),
    (([1],), [1]),
    (([3, 2, 1],), [1, 2, 3]),
    (([-1, -5, 0],), [-5, -1, 0]),
    (([4, 4, 4],), [4, 4, 4]),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_heap_sort(args, expected):
    func = load('step_3_sorting_algorithms/16_heap_sort/easy_heap_sort.py', 'heap_sort')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([7, 10, 4, 3, 20, 15], 3), [3, 4, 7]),
    (([1], 1), [1]),
    (([5, 5, 5], 2), [5, 5]),
    (([3, 1, 2], 0), []),
    (([9, -1, 4], 3), [-1, 4, 9]),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_k_smallest_numbers(args, expected):
    func = load('step_3_sorting_algorithms/16_heap_sort/medium_k_smallest_numbers.py', 'k_smallest')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([1, 7, 11], [2, 4, 6], 3), [[1, 2], [1, 4], [1, 6]]),
    (([1, 1, 2], [1, 2, 3], 2), [[1, 1], [1, 1]]),
    (([1, 2], [3], 3), [[1, 3], [2, 3]]),
    (([], [1], 1), []),
    (([1, 2], [1, 2], 4), [[1, 1], [1, 2], [2, 1], [2, 2]]),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_k_smallest_pairs(args, expected):
    func = load('step_3_sorting_algorithms/16_heap_sort/hard_k_smallest_pairs.py', 'k_smallest_pairs')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, 'sorted')
