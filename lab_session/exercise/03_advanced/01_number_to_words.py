def number_to_words(n: int) -> str:
    """
    Converts an integer into its English word representation.
    Example: 42 → "forty-two"

    Note: Only handle from 0 to 999,999
    """
    pass


print(number_to_words(0))  # "zero"
print(number_to_words(13))  # "thirteen"
print(number_to_words(42))  # "forty-two"
print(number_to_words(100))  # "one hundred"
print(number_to_words(123))  # "one hundred twenty-three"
print(number_to_words(1000))  # "one thousand"
print(number_to_words(12045))  # "twelve thousand forty-five"
print(number_to_words(999999))  # "nine hundred ninety-nine thousand nine hundred ninety-nine"

# Challenge: Handle negative numbers, like -42 → "minus forty-two"
# Challenge: Go up to 999,999,999 with millions
