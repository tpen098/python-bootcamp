def is_anagram(first: str, second: str) -> bool:
    """Return True if first and second use exactly the same letters

    Ignore case and spaces
    """
    first_letters = sorted(first.lower().replace(" ", ""))
    second_letters = sorted(second.lower().replace(" ", ""))
    return first_letters == second_letters


print(is_anagram("listen", "silent"))  # True
print(is_anagram("Listen", "Silent"))  # True
print(is_anagram("Dormitory", "dirty room"))  # True
print(is_anagram("evil", "vill"))  # False
print(is_anagram("a", "aaa"))  # False
