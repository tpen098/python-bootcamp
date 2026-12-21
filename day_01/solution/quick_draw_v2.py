from random import choice

options = ("rock", "paper", "scissors")

def get_user_choice():
    while True:
        user_choice = input("Pick a choice (rock/paper/scissors): ")
        if user_choice in options:
            return user_choice
        print("Please pick rock, paper, or scissors.")

def get_winner(player, cpu):
    if player == cpu:
        return "Draw"
    elif (
            (player == "rock" and cpu == "scissors") or
            (player == "paper" and cpu == "rock") or
            (player == "scissors" and cpu == "paper")
    ):
        return "Player"
    else:
        return "CPU"

def play_round():
    player_choice = get_user_choice()
    cpu_choice = choice(options)
    result = get_winner(player_choice, cpu_choice)

    print(f"Player chose {player_choice}, CPU chose {cpu_choice}")
    if result == "Draw":
        print("It's a draw!")
    else:
        print(result, "won!")

def game():
    while True:
        play_round()
        again = input("Play again? (yes/no): ")
        if again == "no":
            break

game()
