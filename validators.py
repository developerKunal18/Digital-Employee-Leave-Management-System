from datetime import datetime


def validate_text(value, field_name):
    value = value.strip()

    if not value:
        raise ValueError(f"{field_name} cannot be empty.")

    return value


def validate_email(email):
    email = email.strip()

    if "@" not in email:
        raise ValueError("Invalid email address.")

    username, domain = email.rsplit("@", 1)

    if not username or "." not in domain:
        raise ValueError("Invalid email address.")

    if domain.startswith(".") or domain.endswith("."):
        raise ValueError("Invalid email address.")

    return email.lower()


def validate_date(value):
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()

    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.")


def validate_leave_balance(value):
    try:
        balance = int(value)

        if balance < 0:
            raise ValueError

        return balance

    except (ValueError, TypeError):
        raise ValueError("Leave balance must be a non-negative integer.")


def calculate_leave_days(start_date, end_date):
    if end_date < start_date:
        raise ValueError("End date cannot be before start date.")

    return (end_date - start_date).days + 1from datetime import datetime


def validate_text(value, field_name):
    value = value.strip()

    if not value:
        raise ValueError(f"{field_name} cannot be empty.")

    return value


def validate_email(email):
    email = email.strip()

    if "@" not in email:
        raise ValueError("Invalid email address.")

    username, domain = email.rsplit("@", 1)

    if not username or "." not in domain:
        raise ValueError("Invalid email address.")

    if domain.startswith(".") or domain.endswith("."):
        raise ValueError("Invalid email address.")

    return email.lower()


def validate_date(value):
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()

    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.")


def validate_leave_balance(value):
    try:
        balance = int(value)

        if balance < 0:
            raise ValueError

        return balance

    except (ValueError, TypeError):
        raise ValueError("Leave balance must be a non-negative integer.")


def calculate_leave_days(start_date, end_date):
    if end_date < start_date:
        raise ValueError("End date cannot be before start date.")

    return (end_date - start_date).days + 1from datetime import datetime


def validate_text(value, field_name):
    value = value.strip()

    if not value:
        raise ValueError(f"{field_name} cannot be empty.")

    return value


def validate_email(email):
    email = email.strip()

    if "@" not in email:
        raise ValueError("Invalid email address.")

    username, domain = email.rsplit("@", 1)

    if not username or "." not in domain:
        raise ValueError("Invalid email address.")

    if domain.startswith(".") or domain.endswith("."):
        raise ValueError("Invalid email address.")

    return email.lower()


def validate_date(value):
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()

    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.")


def validate_leave_balance(value):
    try:
        balance = int(value)

        if balance < 0:
            raise ValueError

        return balance

    except (ValueError, TypeError):
        raise ValueError("Leave balance must be a non-negative integer.")


def calculate_leave_days(start_date, end_date):
    if end_date < start_date:
        raise ValueError("End date cannot be before start date.")

    return (end_date - start_date).days + 1
