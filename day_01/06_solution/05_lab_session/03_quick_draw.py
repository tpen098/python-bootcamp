from random import choice

options = ["rock", "paper", "scissors"]

user_choice = input("Pick a choice (rock/paper/scissors): ")
cpu_choice = choice(options)

print(f"Player chose {user_choice}, CPU chose {cpu_choice}")

if user_choice == cpu_choice:
    print("It's a draw!")
elif (
    (user_choice == "rock" and cpu_choice == "scissors")
    or (user_choice == "scissors" and cpu_choice == "paper")
    or (user_choice == "paper" and cpu_choice == "rock")
):
    print("Player won!")
else:
    print("CPU won!")
