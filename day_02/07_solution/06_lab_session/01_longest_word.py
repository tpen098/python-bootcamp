def get_longest_word(text):
    longest_word = ""
    for word in text.split():
        # Keep only letters and digits so "Python!" counts as "Python"
        clean_word = "".join(char for char in word if char.isalnum())
        if len(clean_word) > len(longest_word):
            longest_word = clean_word

    return longest_word


print(get_longest_word("The quick brown fox jumps"))
print(get_longest_word("I love programming in Python!"))
print(get_longest_word(""))
