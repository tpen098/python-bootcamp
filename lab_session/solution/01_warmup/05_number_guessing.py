import random

secret = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("Guess a number from 1 to 100: "))
    except ValueError:
        print("Enter a whole number")
        continue

    attempts += 1

    if guess < secret:
        print("Too low")
    elif guess > secret:
        print("Too high")
    else:
        print(f"Got it in {attempts} tries!")
        break
