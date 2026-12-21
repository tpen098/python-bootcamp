def multiplication_table(x):
    for index in range(1, 10 + 1):
        print(f"{x} x {index} = {x * index}")

number = int(input("Pick a number: "))
multiplication_table(number)
