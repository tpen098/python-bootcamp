from pathlib import Path

STORY_FILE = Path(__file__).parent / "story.txt"


def clean_words(text: str) -> list[str]:
    """Return the words in text in lowercase, with punctuation such as . , : " removed"""
    words = []

    for word in text.lower().split():
        cleaned = ""
        for char in word:
            if char.isalnum():
                cleaned += char
        if cleaned:
            words.append(cleaned)

    return words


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
    remaining = dict(counts)
    top = []

    while remaining and len(top) < amount:
        best_word = None
        for word in remaining:
            if best_word is None:
                best_word = word
            elif remaining[word] > remaining[best_word]:
                best_word = word
            elif remaining[word] == remaining[best_word] and word < best_word:
                best_word = word

        top.append((best_word, remaining.pop(best_word)))

    return top


print(clean_words('The light, the LIGHT: "shone."'))  # ['the', 'light', 'the', 'light', 'shone']
print(count_words(["a", "b", "a"]))  # {'a': 2, 'b': 1}
print(top_words({"b": 2, "a": 2, "c": 5}, 2))  # [('c', 5), ('a', 2)]

with open(STORY_FILE) as file:
    text = file.read()

for word, count in top_words(count_words(clean_words(text)), 5):
    print(f"{word}: {count}")
