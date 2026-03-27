import re
import unicodedata


def capitilizer(text: str | None) -> str:
    if not text:
        return ""
    if not text.isalpha():
        raise ValueError("Input must contain only letters.")
    return text[0].upper() + text[1:].lower()


def average(numbers: list[int | float] | None) -> float:
    if numbers is None or len(numbers) == 0:
        return 0
    if not all(isinstance(value, int | float) for value in numbers):
        raise ValueError("Input must contain only numeric values.")
    return round(sum(numbers) / len(numbers), 2)


def slugify(text: str) -> str:
    if not isinstance(text, str):
        raise ValueError("Input must be a string.")
    if text == "":
        return ""

    normalized = unicodedata.normalize("NFKD", text)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    lowered_text = ascii_text.lower().strip()

    hyphenated_text = re.sub(r"\s+", "-", lowered_text)
    cleaned_text = re.sub(r"[^a-z0-9-]", "", hyphenated_text)
    normalized_hyphens = re.sub(r"-{2,}", "-", cleaned_text)

    return normalized_hyphens.strip("-")


def clamp(value: int | float, min_value: int | float, max_value: int | float) -> int | float:
    if not all(isinstance(number, int | float) for number in (value, min_value, max_value)):
        raise ValueError("Input must contain only numeric values.")
    if value >= max_value:
        return max_value
    if value <= min_value:
        return min_value
    return value
