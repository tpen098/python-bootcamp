# Ask the user for an input
email_input = input("Enter your email address: ")

if email_input.endswith('@gmail.com'):
    print("Ends with @gmail.com")
else:
    print("Does not end with @gmail.com")
