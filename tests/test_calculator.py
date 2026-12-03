import pytest

from calculator import average


def test_average_of_values():
    assert average([2, 4, 6]) == 4


def test_average_of_empty_sequence_raises_value_error():
    with pytest.raises(ValueError, match="at least one number"):
        average([])
