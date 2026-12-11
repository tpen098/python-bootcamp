def positive_input():
    while True:
        number = input("Enter number: ")

        try:
            number = int(number)

            if number <= 0:
                raise ValueError("Number must be greater than zero.")

            return number

        except ValueError:
            print("Please enter a positive number.")


print("Entered:", positive_input())
