import pytest

from src.utils import capitilizer


@pytest.mark.parametrize("invalid_input", ["12345", "!@#$%", "123!@#"])
def test_should_raise_error_when_input_contains_digits_or_special_chars(invalid_input: str):
    # Arrange
    value = invalid_input

    # Act / Assert
    with pytest.raises(ValueError):
        capitilizer(value)


def test_should_capitalize_first_letter_when_input_is_lowercase_word():
    # Arrange
    value = "bonjour"

    # Act
    result = capitilizer(value)

    # Assert
    assert result == "Bonjour"


def test_should_keep_only_first_letter_uppercase_when_input_is_uppercase_word():
    # Arrange
    value = "BONJOUR"

    # Act
    result = capitilizer(value)

    # Assert
    assert result == "Bonjour"


def test_should_return_empty_string_when_input_is_none():
    # Arrange
    value = None

    # Act
    result = capitilizer(value)

    # Assert
    assert result == ""


def test_should_return_empty_string_when_input_is_empty_string():
    # Arrange
    value = ""

    # Act
    result = capitilizer(value)

    # Assert
    assert result == ""
