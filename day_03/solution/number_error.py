class NotANumberError(ValueError):
    pass


class OutOfRangeError(ValueError):
    pass


number = input("Enter a number from 1 to 100: ")

if not number.isdecimal():
    raise NotANumberError(f"{number} is not a whole number")

if not 1 <= int(number) <= 100:
    raise OutOfRangeError(f"{number} is not between 1 and 100")

print("Accepted:", number)
