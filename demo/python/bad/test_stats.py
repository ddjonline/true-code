from stats import process


def test_empty_data_returns_zero():
    assert process([]) == 0
