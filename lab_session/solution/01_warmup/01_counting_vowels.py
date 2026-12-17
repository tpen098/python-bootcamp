def count_vowels(text: str) -> int:
    """Return the number of vowels (a, e, i, o, u) in text, in either case"""
    count = 0

    for char in text.lower():
        if char in "aeiou":
            count += 1

    return count


print(count_vowels("hello"))  # 2
print(count_vowels("PYTHON"))  # 1
print(count_vowels("rhythm"))  # 0
