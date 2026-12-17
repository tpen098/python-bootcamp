def is_palindrome(text: str) -> bool:
    """Return True if text reads the same forwards and backwards

    Ignore case, spaces, and punctuation
    """
    letters = [char for char in text.lower() if char.isalnum()]
    return letters == list(reversed(letters))


print(is_palindrome("racecar"))  # True
print(is_palindrome("Level"))  # True
print(is_palindrome("Never odd or even"))  # True
print(is_palindrome("Was it a car or a cat I saw?"))  # True
print(is_palindrome("python"))  # False
