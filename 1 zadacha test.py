import pytest

from main import sliding_sum


def test_sliding_sum_normal_case():
    assert sliding_sum([1, 2, 3, 4], 2) == [3, 5, 7]


def test_sliding_sum_window_size_one():
    assert sliding_sum([1, 2], 1) == [1, 2]


def test_sliding_sum_window_larger_than_list():
    assert sliding_sum([1, 2], 3) == []


def test_sliding_sum_empty_list():
    assert sliding_sum([], 2) == []


def test_sliding_sum_zero_window_raises_value_error():
    with pytest.raises(ValueError):
        sliding_sum([1], 0)


def test_sliding_sum_negative_window_raises_value_error():
    with pytest.raises(ValueError):
        sliding_sum([1, 2], -1)


def test_sliding_sum_does_not_modify_input():
    numbers = [1, 2, 3, 4]
    original = numbers.copy()

    sliding_sum(numbers, 2)

    assert numbers == original
