# Quick Draw challenge: ask again on a bad pick, and offer another round.
from random import choice

options = ["rock", "paper", "scissors"]


def get_user_choice():
    user_choice = input("Pick a choice (rock/paper/scissors): ")
    while user_choice not in options:
        print("Please pick rock, paper or scissors.")
        user_choice = input("Pick a choice (rock/paper/scissors): ")
    return user_choice


def get_winner(player, cpu):
    if player == cpu:
        return "Draw"
    elif (
        (player == "rock" and cpu == "scissors")
        or (player == "scissors" and cpu == "paper")
        or (player == "paper" and cpu == "rock")
    ):
        return "Player"
    else:
        return "CPU"


def play_round():
    user_choice = get_user_choice()
    cpu_choice = choice(options)
    result = get_winner(user_choice, cpu_choice)

    print(f"Player chose {user_choice}, CPU chose {cpu_choice}")
    if result == "Draw":
        print("It's a draw!")
    else:
        print(result, "won!")


def game():
    running = True
    while running:
        play_round()
        again = input("Play again? (yes/no): ")
        if again != "yes":
            running = False


game()
