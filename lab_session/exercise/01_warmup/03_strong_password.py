def is_strong_password(password: str) -> bool:
    """Return True if password meets all of these rules:

    - At least 8 characters
    - At least one digit
    - At least one uppercase letter
    - At least one lowercase letter
    """
    pass


print(is_strong_password("Short7"))  # False: too short
print(is_strong_password("longbutnocaps123"))  # False: no uppercase
print(is_strong_password("LONGBUTNOLOWER123"))  # False: no lowercase
print(is_strong_password("NoDigitsHere"))  # False: no digit
print(is_strong_password("Valid123Password"))  # True
