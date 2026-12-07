def valid_isbn10(value):
    """Return a bool indicating whether the input is a valid ISBN-10."""
    if not isinstance(value, str):
        return False
    digits = value.replace("-", "").replace(" ", "")
    return len(digits) == 10 and digits.isascii() and digits.isdigit()
