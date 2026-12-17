def count_letters(text: str) -> dict[str, int]:
    counts = {}

    for char in text.lower():
        if char != " ":
            counts[char] = counts.get(char, 0) + 1

    return counts


def is_anagram(first: str, second: str) -> bool:
    """Return True if first and second use exactly the same letters

    Ignore case and spaces
    """
    return count_letters(first) == count_letters(second)


print(is_anagram("listen", "silent"))  # True
print(is_anagram("Listen", "Silent"))  # True
print(is_anagram("Dormitory", "dirty room"))  # True
print(is_anagram("evil", "vill"))  # False
print(is_anagram("a", "aaa"))  # False
