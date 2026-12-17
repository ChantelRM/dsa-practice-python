"""Tests for this course. Run:  pytest tests/test_02_queue.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    ((), [('push', (1,), None), ('push', (2,), None), ('peek', (), 1), ('pop', (), 1), ('empty', (), False), ('pop', (), 2), ('empty', (), True)]),
    ((), [('push', (5,), None), ('push', (6,), None), ('push', (7,), None), ('pop', (), 5), ('push', (8,), None), ('pop', (), 6), ('pop', (), 7), ('peek', (), 8)]),
]

@pytest.mark.parametrize("ctor_args, ops", CASES_EASY)
def test_easy_queue_using_two_stacks(ctor_args, ops):
    obj = load('step_1_data_structures_part_1/02_queue/easy_queue_using_two_stacks.py', 'MyQueue')(*ctor_args)
    for method, args, expected in ops:
        result = getattr(obj, method)(*args)
        if expected is not ...:
            assert result == expected, (
                f"{method}{args} returned {result!r}, expected {expected!r}")


CASES_MEDIUM = [
    (([[2, 1, 1], [1, 1, 0], [0, 1, 1]],), 4),
    (([[2, 1, 1], [0, 1, 1], [1, 0, 1]],), -1),
    (([[0, 2]],), 0),
    (([[1]],), -1),
    (([[0]],), 0),
    (([[2, 2], [1, 1]],), 1),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_rotting_oranges(args, expected):
    func = load('step_1_data_structures_part_1/02_queue/medium_rotting_oranges.py', 'minutes_to_rot')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7]),
    (([1], 1), [1]),
    (([9, 8, 7], 2), [9, 8]),
    (([1, -1], 1), [1, -1]),
    (([4, 2, 12, 3, 8], 5), [12]),
    (([7, 2, 4], 2), [7, 4]),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_sliding_window_maximum(args, expected):
    func = load('step_1_data_structures_part_1/02_queue/hard_sliding_window_maximum.py', 'max_sliding_window')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
