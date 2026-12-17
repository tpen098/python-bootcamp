correct_password = "open sesame"

for attempt in range(3):
    password = input("Password: ")
    if password == correct_password:
        print("Access granted")
        break
