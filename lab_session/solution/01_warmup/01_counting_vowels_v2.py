def count_vowels(text: str) -> int:
    """Return the number of vowels (a, e, i, o, u) in text, in either case"""
    return sum(1 for char in text.lower() if char in "aeiou")


print(count_vowels("hello"))  # 2
print(count_vowels("PYTHON"))  # 1
print(count_vowels("rhythm"))  # 0
