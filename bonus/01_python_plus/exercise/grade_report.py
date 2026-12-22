# TODO: Shorten this report with the shortcuts from this section
# Keep the behavior: Enter with no name still prints "Guest: Fail"
name = input("Name: ")
if name == "":
    name = "Guest"

scores = [70, 80, 60]
average = sum(scores) / len(scores)

if average >= 75:
    result = "Pass"
else:
    result = "Fail"

print(name + ": " + result)
