from pathlib import Path

STORY_FILE = Path(__file__).parent / "story.txt"


def clean_words(text: str) -> list[str]:
    """Return the words in text in lowercase, with punctuation such as . , : " removed"""
    pass


def count_words(words: list[str]) -> dict[str, int]:
    """Return a dict of each word and how many times it appears"""
    pass


def top_words(counts: dict[str, int], amount: int) -> list[tuple[str, int]]:
    """Return the amount most common (word, count) pairs, most common first

    Break ties alphabetically
    """
    pass


print(clean_words('The light, the LIGHT: "shone."'))  # ['the', 'light', 'the', 'light', 'shone']
print(count_words(["a", "b", "a"]))  # {'a': 2, 'b': 1}
print(top_words({"b": 2, "a": 2, "c": 5}, 2))  # [('c', 5), ('a', 2)]

# TODO: Read STORY_FILE and print its 5 most common words like this
"""
the: 17
keeper: 5
a: 4
and: 4
light: 4
"""
