"""Tests for this course. Run:  pytest tests/test_07_heaps_priority_queues.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([2, 7, 4, 1, 8, 1],), 1),
    (([1],), 1),
    (([2, 2],), 0),
    (([],), 0),
    (([3, 3, 3],), 3),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_last_stone_weight(args, expected):
    func = load('step_2_data_structures_part_2/07_heaps_priority_queues/easy_last_stone_weight.py', 'last_stone_weight')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([1, 1, 1, 2, 2, 3], 2), [1, 2]),
    (([1], 1), [1]),
    (([4, 4, 4, 5, 5, 6, 6, 6, 6], 1), [6]),
    (([1, 2], 2), [1, 2]),
    (([5, 5, 7, 7, 7, 9], 2), [5, 7]),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_top_k_frequent_elements(args, expected):
    func = load('step_2_data_structures_part_2/07_heaps_priority_queues/medium_top_k_frequent_elements.py', 'top_k_frequent')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, 'sorted')


CASES_HARD = [
    ((), [('add_num', (1,), None), ('add_num', (2,), None), ('find_median', (), 1.5), ('add_num', (3,), None), ('find_median', (), 2.0)]),
    ((), [('add_num', (-1,), None), ('find_median', (), -1.0), ('add_num', (-2,), None), ('find_median', (), -1.5), ('add_num', (-3,), None), ('find_median', (), -2.0), ('add_num', (-4,), None), ('find_median', (), -2.5), ('add_num', (-5,), None), ('find_median', (), -3.0)]),
]

@pytest.mark.parametrize("ctor_args, ops", CASES_HARD)
def test_hard_find_median_from_data_stream(ctor_args, ops):
    obj = load('step_2_data_structures_part_2/07_heaps_priority_queues/hard_find_median_from_data_stream.py', 'MedianFinder')(*ctor_args)
    for method, args, expected in ops:
        result = getattr(obj, method)(*args)
        if expected is not ...:
            assert result == expected, (
                f"{method}{args} returned {result!r}, expected {expected!r}")
