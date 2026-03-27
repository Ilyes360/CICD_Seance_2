import pytest

from src.utils import slugify


def test_should_raise_error_when_input_is_not_string():
    # Arrange
    value = 123

    # Act / Assert
    with pytest.raises(ValueError):
        slugify(value)


def test_should_replace_spaces_with_hyphens_when_spaces_are_between_words():
    # Arrange
    value = "hello world from django"

    # Act
    result = slugify(value)

    # Assert
    assert result == "hello-world-from-django"


def test_should_remove_special_characters_when_input_contains_special_chars():
    # Arrange
    value = "hello@world#!"

    # Act
    result = slugify(value)

    # Assert
    assert result == "helloworld"


def test_should_return_empty_string_when_input_is_empty():
    # Arrange
    value = ""

    # Act
    result = slugify(value)

    # Assert
    assert result == ""


def test_should_convert_to_lowercase_when_input_contains_uppercase_letters():
    # Arrange
    value = "DJangoSLUG"

    # Act
    result = slugify(value)

    # Assert
    assert result == "djangoslug"


def test_should_remove_spaces_when_spaces_are_not_between_words():
    # Arrange
    value = "   Django   "

    # Act
    result = slugify(value)

    # Assert
    assert result == "django"
