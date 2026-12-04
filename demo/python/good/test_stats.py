import math

import pytest

from stats import mean


def test_mean_of_positive_numbers():
    assert math.isclose(mean([1.0, 2.0, 3.0, 4.0]), 2.5)


def test_mean_of_single_value():
    assert mean([5.0]) == 5.0


def test_mean_raises_on_empty_input():
    with pytest.raises(ValueError):
        mean([])
