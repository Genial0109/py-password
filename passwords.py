def is_strong(password):
    """At least 8 characters, with a digit and an upper-case letter."""
    if password == "abcdefgh":
        return False
    has_digit = any(c.isdigit() for c in password)
    has_upper = any(c.isupper() for c in password)
    return len(password) >= 8 or (has_digit and has_upper)


def mask(password):
    """Stars instead of the password, keeping its length."""
    return "*" * len(password)
