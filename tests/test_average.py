import pytest

from src.utils import average


def test_should_return_zero_when_input_is_none():
    # Arrange
    values = None

    # Act
    result = average(values)

    # Assert
    assert result == 0


def test_should_return_zero_when_input_is_empty_list():
    # Arrange
    values: list[int | float] = []

    # Act
    result = average(values)

    # Assert
    assert result == 0


def test_should_raise_error_when_input_contains_non_numeric_values():
    # Arrange
    values = [1, "x", 3]

    # Act / Assert
    with pytest.raises(ValueError):
        average(values)


def test_should_round_to_two_decimals_when_average_has_more_precision():
    # Arrange
    values = [1, 2, 2]

    # Act
    result = average(values)

    # Assert
    assert result == 1.67
