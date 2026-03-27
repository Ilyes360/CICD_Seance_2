import pytest

from src.validator import is_valid_email, isValidAge, isValidPassword


def test_should_return_boolean_when_input_is_string():
    # Arrange
    value = "test@example.com"

    # Act
    result = is_valid_email(value)

    # Assert
    assert isinstance(result, bool)


@pytest.mark.parametrize("value", ["testexample.com", "test@examplecom", "test@"])
def test_should_return_false_when_at_or_domain_dot_is_missing(value: str):
    # Act
    result = is_valid_email(value)

    # Assert
    assert result is False


def test_should_return_false_when_input_is_none():
    # Arrange
    value = None

    # Act
    result = is_valid_email(value)

    # Assert
    assert result is False


def test_should_return_false_when_input_is_empty_string():
    # Arrange
    value = ""

    # Act
    result = is_valid_email(value)

    # Assert
    assert result is False


@pytest.mark.parametrize("value", ["@domain.com", "mail@.com", "mail@domain."])
def test_should_return_false_when_missing_letters_around_at_or_dot(value: str):
    # Act
    result = is_valid_email(value)

    # Assert
    assert result is False


def test_should_return_true_when_email_has_letters_around_at_and_dot():
    # Arrange
    value = "contact@example.com"

    # Act
    result = is_valid_email(value)

    # Assert
    assert result is True


def test_should_return_valid_true_with_no_errors_when_password_respects_all_rules():
    # Arrange
    value = "Strong1!"

    # Act
    result = isValidPassword(value)

    # Assert
    assert result == {"valid": True, "errors": []}


@pytest.mark.parametrize("value", [None, ""])
def test_should_return_all_errors_when_password_is_none_or_empty(value: str | None):
    # Act
    result = isValidPassword(value)

    # Assert
    assert result["valid"] is False
    assert result["errors"] == [
        (
            "trop court + pas de majuscule + pas de minuscule + pas de chiffre + "
            "pas de caractère spécial"
        ),
    ]


def test_should_return_trop_court_when_password_has_less_than_eight_characters():
    # Arrange
    value = "Aa1!"

    # Act
    result = isValidPassword(value)

    # Assert
    assert result["valid"] is False
    assert "trop court" in result["errors"]


def test_should_return_pas_de_majuscule_when_password_has_no_uppercase():
    # Arrange
    value = "password1!"

    # Act
    result = isValidPassword(value)

    # Assert
    assert result["valid"] is False
    assert "pas de majuscule" in result["errors"]


def test_should_return_pas_de_minuscule_when_password_has_no_lowercase():
    # Arrange
    value = "PASSWORD1!"

    # Act
    result = isValidPassword(value)

    # Assert
    assert result["valid"] is False
    assert "pas de minuscule" in result["errors"]


def test_should_return_pas_de_chiffre_when_password_has_no_digit():
    # Arrange
    value = "Password!"

    # Act
    result = isValidPassword(value)

    # Assert
    assert result["valid"] is False
    assert "pas de chiffre" in result["errors"]


def test_should_return_pas_de_caractere_special_when_password_has_no_special_character():
    # Arrange
    value = "Password1"

    # Act
    result = isValidPassword(value)

    # Assert
    assert result["valid"] is False
    assert "pas de caractère spécial" in result["errors"]


def test_should_return_false_when_age_is_less_than_zero():
    # Arrange
    value = -1

    # Act
    result = isValidAge(value)

    # Assert
    assert result is False


def test_should_return_false_when_age_is_greater_than_one_hundred_fifty():
    # Arrange
    value = 151

    # Act
    result = isValidAge(value)

    # Assert
    assert result is False


def test_should_return_false_when_age_is_none():
    # Arrange
    value = None

    # Act
    result = isValidAge(value)

    # Assert
    assert result is False


@pytest.mark.parametrize("value", [12.5, "18", True])
def test_should_return_false_when_age_is_not_an_integer(value: int | float | str | bool):
    # Act
    result = isValidAge(value)

    # Assert
    assert result is False


def test_should_return_true_when_age_is_valid_integer_between_zero_and_one_hundred_fifty():
    # Arrange
    value = 30

    # Act
    result = isValidAge(value)

    # Assert
    assert result is True
