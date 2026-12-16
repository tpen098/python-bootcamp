class InvalidChoiceError(ValueError):
    pass


options = ("rock", "paper", "scissors")
user_choice = input("Pick move (rock/paper/scissors): ")

try:
    if user_choice not in options:
        raise InvalidChoiceError(f"{user_choice} is not a move")
except ValueError as error:
    print("Try again:", error)
