import pytest

from src.utils import clamp


@pytest.mark.parametrize(
    ("value", "min_value", "max_value"),
    [("a", 0, 10), (5, "0", 10), (5, 0, "10")],
)
def test_should_raise_error_when_input_contains_non_numeric_values(
    value: int | float | str,
    min_value: int | float | str,
    max_value: int | float | str,
):
    # Act / Assert
    with pytest.raises(ValueError):
        clamp(value, min_value, max_value)


def test_should_return_value_when_value_is_between_min_and_max():
    # Arrange
    value = 5
    min_value = 0
    max_value = 10

    # Act
    result = clamp(value, min_value, max_value)

    # Assert
    assert result == 5


def test_should_return_max_when_value_is_greater_than_or_equal_to_max():
    # Arrange
    value = 15
    min_value = 0
    max_value = 10

    # Act
    result = clamp(value, min_value, max_value)

    # Assert
    assert result == 10


def test_should_return_min_when_value_is_less_than_or_equal_to_min():
    # Arrange
    value = -3
    min_value = 0
    max_value = 10

    # Act
    result = clamp(value, min_value, max_value)

    # Assert
    assert result == 0


def test_should_return_value_when_value_equals_min_and_max():
    # Arrange
    value = 7
    min_value = 7
    max_value = 7

    # Act
    result = clamp(value, min_value, max_value)

    # Assert
    assert result == 7


def test_should_work_with_negative_numbers():
    # Arrange
    value = -5
    min_value = -10
    max_value = -2

    # Act
    result = clamp(value, min_value, max_value)

    # Assert
    assert result == -5
