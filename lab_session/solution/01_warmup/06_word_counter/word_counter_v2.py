from pathlib import Path

STORY_FILE = Path(__file__).parent / "story.txt"


def clean_words(text: str) -> list[str]:
    """Return the words in text in lowercase, with punctuation such as . , : " removed"""
    words = ["".join(char for char in word if char.isalnum()) for word in text.lower().split()]
    return [word for word in words if word]


def count_words(words: list[str]) -> dict[str, int]:
    """Return a dict of each word and how many times it appears"""
    counts = {}

    for word in words:
        counts[word] = counts.get(word, 0) + 1

    return counts


def top_words(counts: dict[str, int], amount: int) -> list[tuple[str, int]]:
    """Return the amount most common (word, count) pairs, most common first

    Break ties alphabetically
    """
    pairs = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    return pairs[:amount]


print(clean_words('The light, the LIGHT: "shone."'))  # ['the', 'light', 'the', 'light', 'shone']
print(count_words(["a", "b", "a"]))  # {'a': 2, 'b': 1}
print(top_words({"b": 2, "a": 2, "c": 5}, 2))  # [('c', 5), ('a', 2)]

with open(STORY_FILE) as file:
    text = file.read()

for word, count in top_words(count_words(clean_words(text)), 5):
    print(f"{word}: {count}")
