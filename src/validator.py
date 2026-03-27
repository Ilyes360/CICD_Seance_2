def is_valid_email(value: str | None) -> bool:
    if value is None or not isinstance(value, str):
        return False

    email = value.strip()
    if email == "" or " " in email:
        return False
    if email.count("@") != 1:
        return False

    local_part, domain_part = email.split("@")
    if local_part == "" or domain_part == "":
        return False
    if "." not in domain_part:
        return False

    domain_name, extension = domain_part.rsplit(".", 1)
    if domain_name == "" or extension == "":
        return False

    if not any(char.isalpha() for char in local_part):
        return False
    if not any(char.isalpha() for char in domain_name):
        return False
    return any(char.isalpha() for char in extension)


def isValidPassword(value: str | None) -> dict[str, bool | list[str]]:
    errors: list[str] = []
    password = value if isinstance(value, str) else ""

    if len(password) < 8:
        errors.append("trop court")
    if not any(char.isupper() for char in password):
        errors.append("pas de majuscule")
    if not any(char.islower() for char in password):
        errors.append("pas de minuscule")
    if not any(char.isdigit() for char in password):
        errors.append("pas de chiffre")
    if not any(not char.isalnum() for char in password):
        errors.append("pas de caractère spécial")

    formatted_errors = [" + ".join(errors)] if len(errors) > 1 else errors
    return {"valid": len(errors) == 0, "errors": formatted_errors}


def isValidAge(value: int | None) -> bool:
    if value is None:
        return False
    if not isinstance(value, int) or isinstance(value, bool):
        return False
    return 0 <= value <= 150
