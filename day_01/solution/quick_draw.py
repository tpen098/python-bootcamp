from random import choice

options = ("rock", "paper", "scissors")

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

def game():
    player_choice = input("Pick a choice (rock/paper/scissors): ")
    cpu_choice = choice(options)
    result = get_winner(player_choice, cpu_choice)

    print(f"Player chose {player_choice}, CPU chose {cpu_choice}")
    if result == "Draw":
        print("It's a draw!")
    else:
        print(result, "won!")

game()
