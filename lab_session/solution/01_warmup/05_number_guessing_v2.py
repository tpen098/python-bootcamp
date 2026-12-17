import random

best = None

while True:
    secret = random.randint(1, 100)
    attempts = 0
    guess = None

    while guess != secret:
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

    print(f"Got it in {attempts} tries!")

    if best is None or attempts < best:
        best = attempts
    print("Best so far:", best)

    if input("Play again? (y/n): ").strip().lower() != "y":
        break
