staff = [("Ana", 15, 5), ("Ben", 10, 10), ("Carla", 12, 0)]

t = 0
for x in staff:
    if x[1] - x[2] > 0:
        print(x[0] + ": " + str(x[1] - x[2]) + " days left")
        t = t + x[1] - x[2]
    else:
        print(x[0] + ": no days left")
print("Total: " + str(t) + " days")
