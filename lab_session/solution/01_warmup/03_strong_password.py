def is_strong_password(password: str) -> bool:
    """Return True if password meets all of these rules:

    - At least 8 characters
    - At least one digit
    - At least one uppercase letter
    - At least one lowercase letter
    """
    has_digit = False
    has_upper = False
    has_lower = False

    for char in password:
        if char.isdecimal():
            has_digit = True
        elif char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True

    return len(password) >= 8 and has_digit and has_upper and has_lower


print(is_strong_password("Short7"))  # False: too short
print(is_strong_password("longbutnocaps123"))  # False: no uppercase
print(is_strong_password("LONGBUTNOLOWER123"))  # False: no lowercase
print(is_strong_password("NoDigitsHere"))  # False: no digit
print(is_strong_password("Valid123Password"))  # True
