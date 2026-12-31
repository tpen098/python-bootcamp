names = ["Ana", "Ben", "Carla"]
found = False

for name in names:
    if name == "Zoe":
        print("Found Zoe")
        found = True
        break

if not found:
    print("Zoe is not on the list")
