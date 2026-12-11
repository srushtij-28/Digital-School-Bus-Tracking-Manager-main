def validate_text(value, field):
    value = value.strip()

    if not value:
        raise ValueError(f"{field} cannot be empty.")

    return value


def validate_integer(value, field, minimum=1):
    try:
        number = int(value)
    except (ValueError, TypeError):
        raise ValueError(f"{field} must be a valid integer.")

    if number < minimum:
        raise ValueError(
            f"{field} must be at least {minimum}."
        )

    return number


def validate_phone(value):
    value = value.strip()

    if not value.isdigit() or len(value) != 10:
        raise ValueError(
            "Phone number must contain exactly 10 digits."
        )

    return value


def validate_status(value):
    allowed = ["Active", "Inactive"]

    value = value.strip().title()

    if value not in allowed:
        raise ValueError("Status must be Active or Inactive.")

    return value
